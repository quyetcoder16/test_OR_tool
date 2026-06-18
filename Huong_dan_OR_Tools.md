# Hướng Dẫn Sử Dụng Google OR-Tools (CP-SAT Solver)

**Google OR-Tools** là một bộ thư viện mã nguồn mở khổng lồ của Google chuyên để giải quyết các bài toán Tối ưu hóa tổ hợp (Combinatorial Optimization).
Đối với các bài toán **Lập lịch (Scheduling), Phân công (Assignment) hoặc Xếp bao lô (Packing)**, thuật toán phù hợp và mạnh mẽ nhất trong OR-Tools là **CP-SAT Solver** (Constraint Programming - Boolean Satisfiability).

Dưới đây là cẩm nang chi tiết để bạn tự xây dựng bất kỳ bài toán tối ưu nào bằng `CP-SAT` trong Python.

---

## 1. Quy Trình 4 Bước Cốt Lõi

Bất kể bài toán của bạn phức tạp đến đâu (từ xếp lịch y tá cho đến tìm đường đi tối ưu), mọi mô hình CP-SAT đều tuân theo đúng 4 bước sau:

```python
from ortools.sat.python import cp_model

# 1. Khởi tạo Mô hình
model = cp_model.CpModel()

# 2. Tạo Biến Quyết Định (Decision Variables)
x = model.NewIntVar(0, 10, 'x')
y = model.NewIntVar(0, 10, 'y')

# 3. Đặt Ràng Buộc (Constraints)
model.Add(x + y == 10)
model.Add(x > y)

# 4. Xác định Hàm Mục Tiêu (Objective) và Giải (Solve)
model.Maximize(x + 2 * y)
solver = cp_model.CpSolver()
status = solver.Solve(model)

if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(f"Giá trị x: {solver.Value(x)}, Giá trị y: {solver.Value(y)}")
```

---

## 2. Cách Tạo Biến (Variables)

Biến là thứ mà thuật toán sẽ thay đổi giá trị liên tục để tìm ra kết quả. Có 2 loại biến chính trong CP-SAT:

### A. Biến Số Nguyên (Integer Variable)
Dùng khi đại lượng là một con số đếm được (Số lượng hàng hóa, Số giờ làm...).
```python
# Tạo biến n có giá trị từ 0 đến 100
n = model.NewIntVar(0, 100, 'so_luong')
```

### B. Biến Boolean (Nhị phân)
Rất quan trọng trong các bài toán **Lập lịch**. Giá trị chỉ có `1` (True) hoặc `0` (False). Dùng để trả lời câu hỏi: *Có làm hay không? Có xếp người này vào giờ này không?*
```python
# is_working = 1 (Đi làm), 0 (Nghỉ)
is_working = model.NewBoolVar('is_working')
```

---

## 3. Các Loại Ràng Buộc Phổ Biến (Constraints)

Đây là nơi tạo nên sức mạnh của OR-Tools. Bạn sử dụng `model.Add...()` để thiết lập các luật lệ.

### A. Ràng buộc Toán học cơ bản
```python
model.Add(x + y <= 10)  # Tổng không quá 10
model.Add(x == y)       # Hai biến phải bằng nhau
model.Add(x != y)       # Hai biến phải khác nhau
```

### B. Ràng buộc Logic (Chỉ áp dụng cho Biến Boolean)
**Implication (Hệ quả):** Ký hiệu Nếu A xảy ra thì B bắt buộc xảy ra.
```python
# Nếu is_working == True thì x phải bằng 5
model.AddImplication(is_working, x == 5)
```

### C. Ràng buộc Tập hợp & Mảng
Rất hay dùng khi xếp lịch phân công.

**Chỉ được chọn đúng 1 (Exactly One):**
```python
# Nhân viên A chỉ được xếp làm đúng 1 ca trong 3 ca (Sáng, Chiều, Tối)
model.AddExactlyOne([ca_sang, ca_chieu, ca_toi])
```

**Chọn tối đa 1 (At Most One):**
```python
# Nhân viên B có thể làm 1 ca hoặc Nghỉ (không làm ca nào)
model.AddAtMostOne([ca_sang, ca_chieu, ca_toi])
```

**Khác biệt toàn bộ (All Different):**
```python
# Mỗi công việc phải được làm bởi một người khác nhau
model.AddAllDifferent([nguoi_lam_job1, nguoi_lam_job2, nguoi_lam_job3])
```

---

## 4. Hàm Mục Tiêu (Objective Function)

Nếu bạn chỉ cần tìm **một** lịch hợp lệ (bất kể tốt hay xấu), bạn không cần đặt Hàm mục tiêu. Nhưng nếu bạn muốn lịch **tốt nhất**, bạn phải xác định hàm tối ưu:

**Tối đa hóa (Maximize):** Thường dùng cho Doanh thu, Số lượng khách hàng được phục vụ.
```python
model.Maximize(loi_nhuan_A + loi_nhuan_B)
```

**Tối thiểu hóa (Minimize):** Thường dùng cho Chi phí, Khoảng cách, Thời gian trễ, Điểm phạt (Penalties).
```python
model.Minimize(tong_chi_phi)
```

---

## 5. Mẹo "Vàng" Khi Làm Bài Toán Lập Lịch (Scheduling)

Hãy sử dụng **Mảng Đa Chiều với Biến Boolean (Multi-dimensional Boolean Arrays)**.

Khi lập lịch, hãy tưởng tượng một lưới 3 chiều: Nhân viên (E) x Khung giờ (S) x Ngày (D).
Cách khai báo cực kỳ chuẩn mực trong OR-Tools:
```python
x = {}
for e in employees:
    for s in shifts:
        for d in days:
            x[e, s, d] = model.NewBoolVar(f'NhanVien_{e}_Ca_{s}_Ngay_{d}')
```

Lúc này, các ràng buộc trở nên rất dễ viết:
```python
# Luật: Mỗi nhân viên chỉ làm đúng 1 ca mỗi ngày (hoặc nghỉ)
for e in employees:
    for d in days:
         model.AddAtMostOne(x[e, s, d] for s in shifts)

# Luật: Mỗi ca phải có đủ 2 người trực
for d in days:
    for s in shifts:
         model.Add(sum(x[e, s, d] for e in employees) == 2)
```

## 6. Đọc Trạng Thái Kết Quả
Hàm `solver.Solve(model)` trả về một trong 4 trạng thái:
1. `cp_model.OPTIMAL`: Đã tìm được kết quả tuyệt đối hoàn hảo nhất.
2. `cp_model.FEASIBLE`: Tìm được kết quả thỏa mãn, nhưng chưa chắc là tốt nhất (Do bị giới hạn thời gian chạy).
3. `cp_model.INFEASIBLE`: Không thể giải được vì các luật bạn đặt ra đá nhau (Ví dụ bắt buộc 2 người trực nhưng chỉ có 1 nhân viên).
4. `cp_model.UNKNOWN`: Thuật toán không thể tìm ra gì trong thời gian bạn cho phép.
