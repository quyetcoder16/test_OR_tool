# Hướng Dẫn Cài Đặt Môi Trường và Thư Viện Chi Tiết

Tài liệu này hướng dẫn bạn cách kích hoạt môi trường ảo (virtual environment) và cài đặt đầy đủ các thư viện cần thiết để chạy các đoạn mã lập lịch khám bệnh và lịch làm việc bằng Google OR-Tools.

---

## 1. Kích hoạt môi trường ảo (Virtual Environment)

Vì bạn đã tạo sẵn môi trường ảo (venv), bước đầu tiên mỗi khi làm việc là phải **kích hoạt (activate)** nó. Tùy thuộc vào hệ điều hành và công cụ dòng lệnh bạn đang dùng, hãy chạy lệnh tương ứng tại thư mục gốc của dự án (`d:\FPT\Capstone\demo_lap_lich`):

**Trên Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Trên Windows (Command Prompt - CMD):**
```cmd
.\venv\Scripts\activate.bat
```

**Trên macOS / Linux:**
```bash
source venv/bin/activate
```

> [!TIP]
> **Dấu hiệu thành công:** Sau khi chạy lệnh, bạn sẽ thấy chữ `(venv)` xuất hiện ở đầu dòng lệnh trong Terminal. Điều này báo hiệu bạn đang ở trong môi trường ảo độc lập. Để thoát môi trường ảo, bạn chỉ cần gõ lệnh `deactivate`.

---

## 2. Cài đặt các thư viện cần thiết

Sau khi môi trường ảo đã được kích hoạt, bạn tiến hành cài đặt các thư viện lõi phục vụ cho thuật toán lập lịch và xuất báo cáo. 

Chạy lệnh sau trong Terminal (đảm bảo Terminal vẫn đang có chữ `(venv)`):

```bash
pip install ortools pandas openpyxl absl-py
```

### Giải thích công dụng của từng thư viện:
- **`ortools`**: Bộ thư viện AI tối ưu hóa của Google. Chứa bộ giải CP-SAT dùng để tính toán và xếp lịch.
- **`pandas`**: Thư viện xử lý dữ liệu dạng bảng cực kỳ mạnh mẽ, giúp cấu trúc dữ liệu trước khi xuất.
- **`openpyxl`**: Thư viện nền tảng giúp Python có thể tạo, đọc và ghi file Excel thực tế (`.xlsx`).
- **`absl-py`**: (Tùy chọn) Thư viện của Google để chạy tệp `shift_scheduling_sat.py` (cung cấp bộ cấu hình dòng lệnh chuẩn).

---

## 3. Tạo file `requirements.txt` (Khuyên dùng)

Để tiện lợi cho sau này hoặc khi chuyển sang máy khác, bạn nên lưu danh sách thư viện này vào tệp `requirements.txt`. Bạn có thể tạo file `requirements.txt` bằng cách chạy lệnh:

```bash
pip freeze > requirements.txt
```
Lần sau, nếu mang dự án sang máy tính khác, bạn chỉ cần tạo venv mới và chạy lệnh:
```bash
pip install -r requirements.txt
```

---

## 4. Kiểm tra cài đặt và Chạy thử chương trình

Sau khi hoàn tất cài đặt, hãy xác nhận xem mọi thứ đã hoạt động bình thường chưa bằng cách chạy thử một trong hai tệp mã nguồn:

**Chạy tệp xếp lịch bệnh nhân:**
```bash
python patient_scheduling.py
```
> **Kết quả mong đợi:** Terminal in ra thông báo `Tổng số bệnh nhân được xếp lịch...` và tạo ra tệp Excel `patient_schedule_report_full.xlsx`.

**Chạy tệp xếp lịch nhân viên:**
```bash
python shift_scheduling_sat.py
```
> **Kết quả mong đợi:** Terminal in ra các lịch sắp xếp và tạo ra tệp CSV `schedule_report.csv`.

Nếu gặp bất kỳ lỗi `ModuleNotFoundError` nào, hãy kiểm tra lại xem môi trường ảo `(venv)` đã thực sự được kích hoạt lúc bạn gõ lệnh `pip install` hay chưa nhé!
