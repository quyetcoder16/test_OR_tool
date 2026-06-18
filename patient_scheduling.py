from ortools.sat.python import cp_model

def solve_patient_scheduling():
    model = cp_model.CpModel()

    # --- DỮ LIỆU ĐẦU VÀO GỈA ĐỊNH ---
    # 1. Chuyên khoa và Bác sĩ
    specialties = ['Tim mạch', 'Da liễu']
    doctors = {
        0: {'name': 'Bác sĩ A', 'specialty': 'Tim mạch'},
        1: {'name': 'Bác sĩ B', 'specialty': 'Da liễu'}
    }

    # 2. Khung giờ (Mỗi slot 30 phút, từ 8h00 - 10h00 -> 4 slots)
    num_slots = 4 
    slot_names = ['08:00', '08:30', '09:00', '09:30']

    # 3. Yêu cầu của bệnh nhân: 10 bệnh nhân Tim mạch, 10 bệnh nhân Da liễu
    patients = []
    for i in range(10):
        # Bệnh nhân chẵn rảnh mọi khung giờ, bệnh nhân lẻ rảnh 2 khung giờ cố định
        slots = [0, 1, 2, 3] if i % 2 == 0 else [i % 4, (i+1) % 4]
        patients.append({'id': i, 'specialty': 'Tim mạch', 'preferred_slots': slots})
        
    for i in range(10, 20):
        slots = [0, 1, 2, 3] if i % 2 == 0 else [i % 4, (i+1) % 4]
        patients.append({'id': i, 'specialty': 'Da liễu', 'preferred_slots': slots})

    # Sức chứa của 1 slot cho 1 bác sĩ
    # Đặt MAX_PATIENTS_PER_SLOT = 2 để áp dụng mô hình OVERBOOKING (Ghi đè) đề phòng No-show
    MAX_PATIENTS_PER_SLOT = 2 

    # --- BIẾN QUYẾT ĐỊNH ---
    # x[p, d, s] = True nếu bệnh nhân p được khám bởi bác sĩ d vào slot s
    x = {}
    for p in patients:
        for d_id, d_info in doctors.items():
            for s in range(num_slots):
                x[p['id'], d_id, s] = model.NewBoolVar(f"x_p{p['id']}_d{d_id}_s{s}")

    # --- RÀNG BUỘC CỨNG ---
    # 1. Mỗi bệnh nhân được xếp tối đa 1 slot và 1 bác sĩ
    for p in patients:
        model.AddAtMostOne(x[p['id'], d_id, s] 
                           for d_id in doctors 
                           for s in range(num_slots))

    # 2. Bệnh nhân khám đúng chuyên khoa
    for p in patients:
        for d_id, d_info in doctors.items():
            if p['specialty'] != d_info['specialty']:
                for s in range(num_slots):
                    model.Add(x[p['id'], d_id, s] == 0) # Không được khám sai chuyên khoa

    # 3. Bệnh nhân phải khám vào giờ họ rảnh (mong muốn)
    for p in patients:
        for d_id in doctors:
            for s in range(num_slots):
                if s not in p['preferred_slots']:
                    model.Add(x[p['id'], d_id, s] == 0)

    # 4. Sức chứa của bác sĩ (Overbooking limit)
    for d_id in doctors:
        for s in range(num_slots):
            model.Add(sum(x[p['id'], d_id, s] for p in patients) <= MAX_PATIENTS_PER_SLOT)

    # --- HÀM MỤC TIÊU ---
    # Mục tiêu: Tối đa hóa số lượng bệnh nhân được xếp lịch
    model.Maximize(sum(x[p['id'], d_id, s] 
                       for p in patients 
                       for d_id in doctors 
                       for s in range(num_slots)))

    # --- GIẢI BÀI TOÁN ---
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(f"Tong so benh nhan duoc xep lich: {int(solver.ObjectiveValue())} / {len(patients)}")
        
        import pandas as pd
        excel_data = []
        for s in range(num_slots):
            row = {'Thời gian (Slot)': slot_names[s]}
            for d_id, d_info in doctors.items():
                assigned_patients = []
                for p in patients:
                    if solver.BooleanValue(x[p['id'], d_id, s]):
                        assigned_patients.append(f"BN {p['id']}")
                
                doc_col = f"{d_info['name']} ({d_info['specialty']})"
                if assigned_patients:
                    row[doc_col] = ", ".join(assigned_patients)
                else:
                    row[doc_col] = "[Trống]"
            excel_data.append(row)
            
        df = pd.DataFrame(excel_data)
        excel_filename = "patient_schedule_report_full.xlsx"
        df.to_excel(excel_filename, index=False)
        print(f"\n=> Successfully saved the patient schedule report to: {excel_filename}")
    else:
        print("Không tìm thấy giải pháp.")

if __name__ == '__main__':
    solve_patient_scheduling()
