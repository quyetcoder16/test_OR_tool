# Hướng Dẫn Sử Dụng: Mã Nguồn Xếp Lịch Khám Bệnh (`patient_scheduling.py`)

Tài liệu này hướng dẫn bạn cách tùy chỉnh, cấu hình và chạy tệp `patient_scheduling.py` để áp dụng thuật toán OR-Tools vào bài toán xếp lịch phòng khám của riêng bạn.

## 1. Yêu Cầu Cài Đặt (Prerequisites)

Để chạy được mã nguồn này, môi trường Python của bạn cần được cài đặt các thư viện sau. Nếu chưa cài, hãy mở Terminal/Command Prompt và chạy lệnh:

```bash
pip install ortools pandas openpyxl
```
*Ghi chú: `ortools` là thuật toán lõi, `pandas` và `openpyxl` dùng để xuất báo cáo ra file Excel.*

---

## 2. Cấu Hình Dữ Liệu Đầu Vào (Input Data)

Mã nguồn hiện tại sử dụng dữ liệu giả định (mock data). Để tích hợp dữ liệu thật của phòng khám, bạn cần chỉnh sửa các biến sau trong mã nguồn:

### A. Khai báo Bác sĩ và Chuyên khoa
Biến `specialties` và `doctors` chứa thông tin bác sĩ. 
```python
doctors = {
    0: {'name': 'Bác sĩ A', 'specialty': 'Tim mạch'},
    1: {'name': 'Bác sĩ B', 'specialty': 'Da liễu'},
    # Thêm bác sĩ thật của bạn vào đây...
    # 2: {'name': 'Bác sĩ C', 'specialty': 'Nhi khoa'},
}
```

### B. Khai báo Khung Giờ (Slots)
Xác định số lượng khung giờ khám trong ngày và tên hiển thị của chúng. 
```python
num_slots = 4 
slot_names = ['08:00', '08:30', '09:00', '09:30']
# Nếu phòng khám làm cả ngày với 16 slot (mỗi slot 30p), bạn cần tăng num_slots = 16
# và điền đủ 16 mốc thời gian vào slot_names.
```

### C. Khai báo Danh sách Bệnh nhân
Biến `patients` là một mảng (list) chứa các Dictionary. Đây là dữ liệu quan trọng nhất. Mỗi bệnh nhân cần có:
- `id`: Mã số định danh (từ 0, 1, 2...).
- `specialty`: Chuyên khoa họ muốn khám (Phải khớp chính xác với phần khai báo bác sĩ).
- `preferred_slots`: Danh sách các khung giờ (chỉ số index) mà bệnh nhân rảnh.
```python
patients = [
    # Bệnh nhân này chỉ rảnh vào slot 0 (08:00) hoặc slot 1 (08:30)
    {'id': 0, 'specialty': 'Tim mạch', 'preferred_slots': [0, 1]},
]
```

---

## 3. Điều Chỉnh Tham Số Chiến Lược (Configuration)

Tham số quan trọng nhất để điều khiển công suất phòng khám là **`MAX_PATIENTS_PER_SLOT`**.

- **Khám VIP/Riêng tư (`MAX_PATIENTS_PER_SLOT = 1`)**: Mỗi 30 phút bác sĩ chỉ gặp đúng 1 bệnh nhân. Lịch sẽ rất thưa nhưng đảm bảo không bị trễ nải.
- **Áp dụng Overbooking (`MAX_PATIENTS_PER_SLOT = 2` hoặc cao hơn)**: Cho phép xếp tối đa 2 người vào 1 slot. Dùng khi bạn lường trước tỉ lệ bệnh nhân không đến (no-show) cao để tránh lãng phí thời gian của bác sĩ. 

---

## 4. Chạy Chương Trình

Mở Terminal tại thư mục chứa tệp và chạy lệnh:
```bash
python patient_scheduling.py
```

### Đọc hiểu kết quả hiển thị trên Terminal:
```text
Tong so benh nhan duoc xep lich: 16 / 20
=> Successfully saved the patient schedule report to: patient_schedule_report_full.xlsx
```
- **16 / 20**: Có nghĩa là thuật toán đã tìm ra cách tối ưu nhất để xếp được 16 người. Do giới hạn sức chứa, 4 người còn lại không thể được xếp lịch trong hôm nay.
- Nếu bạn thấy `Không tìm thấy giải pháp`, nghĩa là các luật cứng đã mâu thuẫn nhau (Ví dụ: 10 bệnh nhân đòi khám lúc 8h00 nhưng sức chứa chỉ có 1).

---

## 5. Xem Báo Cáo Excel

Chương trình sẽ tự động sinh ra một file tên là **`patient_schedule_report_full.xlsx`**.
Mở file này bằng Excel, bạn sẽ thấy lịch khám chi tiết cho từng bác sĩ ở từng khung giờ. 

**Lưu ý:** Nếu file Excel đang được mở lúc bạn chạy lại lệnh Python, hệ thống sẽ báo lỗi `Permission denied` vì không thể ghi đè file. Hãy đóng file Excel trước khi chạy lại thuật toán.
