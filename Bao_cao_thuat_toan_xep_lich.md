# Báo Cáo: Giải Pháp Thuật Toán Xếp Lịch Khám Bệnh Trực Tuyến

## 1. Phát Biểu Bài Toán

Trong môi trường y tế thực tế, việc xếp lịch khám đối mặt với nhiều thách thức:
- **Tài nguyên giới hạn:** Bác sĩ có chuyên môn riêng biệt và chỉ có mặt trong các khung giờ cố định.
- **Yêu cầu khắt khe:** Bệnh nhân chỉ rảnh vào một số khung giờ nhất định và cần khám đúng chuyên khoa.
- **Yếu tố bất định (Uncertainty):** Tỉ lệ bệnh nhân đặt lịch nhưng không đến (No-show) có thể dao động từ 15% - 30%, gây lãng phí thời gian của bác sĩ. Ngược lại, bệnh nhân đến muộn hoặc khám lâu hơn dự kiến sẽ gây trễ nải toàn bộ hệ thống.

**Mục tiêu:** Xây dựng một hệ thống xếp lịch tự động nhằm tối đa hóa hiệu suất làm việc của phòng khám, hạn chế thời gian "chết" của bác sĩ mà vẫn đảm bảo trải nghiệm bệnh nhân.

---

## 2. Mô Hình Toán Học (Constraint Programming)

Bài toán được giải quyết thông qua phương pháp **Lập trình Thỏa mãn Ràng buộc (Constraint Programming - CP)** với bộ giải `CP-SAT` của Google.

### Biến Quyết Định (Decision Variables)
Gọi X_p_d_s là biến Boolean (Nhị phân):
- X_p_d_s = 1: Nếu bệnh nhân p được xếp lịch khám với bác sĩ d vào khung giờ (slot) s.
- X_p_d_s = 0: Nếu ngược lại.

### Hàm Mục Tiêu (Objective Function)
Tối đa hóa tổng số bệnh nhân được xếp lịch thành công.
Maximize(Sum(X_p_d_s))

Trong môi trường thực tế, ta có thể nhân thêm **Trọng số (Weight)** vào hàm mục tiêu. Ví dụ: Bệnh nhân cấp cứu hoặc bệnh nhân VIP sẽ có trọng số cao hơn, ép thuật toán phải ưu tiên xếp lịch cho họ trước khi hệ thống quá tải.

### Các Ràng Buộc Cứng (Hard Constraints)
Thuật toán tuyệt đối không được vi phạm các luật sau:
1. **Ràng buộc duy nhất:** Mỗi bệnh nhân chỉ được xếp tối đa vào 1 khung giờ và 1 bác sĩ.
2. **Ràng buộc chuyên môn:** Bệnh nhân khám chuyên khoa nào bắt buộc phải gặp bác sĩ thuộc chuyên khoa đó.
3. **Ràng buộc thời gian:** Khung giờ được gán s phải nằm trong danh sách khung giờ rảnh của bệnh nhân.

---

## 3. Chiến Lược Xử Lý Rủi Ro (No-show & Đi Muộn)

Vì CP-SAT là một thuật toán tất định (Deterministic), nó không tự đối phó được với sự ngẫu nhiên. Để mô hình này hoạt động hiệu quả trong thực tế, ta áp dụng 2 chiến lược điều phối vào Ràng buộc Sức chứa (Capacity Constraint):

### A. Chiến lược Overbooking (Ghi đè)
Thay vì quy định 1 slot (30 phút) chỉ nhận 1 bệnh nhân, ta điều chỉnh giới hạn sức chứa lên thành K người:
Sum(X_p_d_s) <= K (Với mọi d, s)

Với bài toán demo, ta chọn K=2.
*Lý thuyết đằng sau:* Bằng cách khai thác xác suất No-show, việc gán 2 người vào 1 slot giúp tối đa hóa tỉ lệ lấp đầy. Nếu 1 người vắng mặt, bác sĩ vẫn có bệnh nhân để khám.

### B. Chiến lược Thời gian Đệm (Buffering)
Để giải quyết tình huống xấu nhất (cả 2 bệnh nhân trong slot Overbooking đều đến), ta chèn các **Slot Đệm**. 
*Quy tắc:* Sau mỗi 4-5 slots liên tục, thuật toán sẽ khóa cứng 1 nửa slot (hoặc cấm gán bệnh nhân vào slot đó). Nếu bác sĩ đang bị trễ tiến độ, họ sẽ dùng khoảng thời gian đệm này để "trả nợ" thời gian, ngăn chặn hiệu ứng trễ dây chuyền lan sang buổi chiều.

---

## 4. Đánh Giá Thuật Toán CP-SAT

### Ưu điểm
- **Hiệu suất cực cao:** Với bài toán quy mô nhỏ (vài chục bác sĩ, hàng trăm bệnh nhân), CP-SAT có thể tìm ra nghiệm tối ưu 100% chỉ trong chớp mắt (< 1 giây) nhờ khả năng cắt tỉa nhánh thông minh.
- **Tính linh hoạt:** Rất dễ dàng thêm các luật kinh doanh phức tạp (Ví dụ: Bác sĩ A không muốn khám 2 bệnh nhân liên tiếp, Bác sĩ B cần nghỉ giải lao lúc 10h).

### Nhược điểm
- **Khả năng mở rộng (Scalability):** Nếu số lượng bệnh nhân lên tới hàng chục nghìn người cùng lúc, số lượng biến Boolean sẽ bùng nổ, gây chậm hệ thống.
- **Tính Batch (Xử lý theo lô):** CP-SAT tối ưu nhất khi đã gom đủ dữ liệu bệnh nhân rồi mới chạy. Trong khi thực tế bệnh nhân thường đặt lịch *online theo thời gian thực* (ai đến trước phục vụ trước).

**Giải pháp cho hệ thống thực tế:** Hệ thống Booking Online nên dùng thuật toán tham lam (Greedy) hoặc tra cứu trực tiếp trong Database để xếp lịch Real-time cho bệnh nhân dựa trên số lượng Slot còn trống. Thuật toán CP-SAT này nên được dùng ở quy mô **Batch Scheduling** (Ví dụ: Chạy lúc 12h đêm để tự động tối ưu hóa, dồn lịch, hoặc tái phân bổ lịch khám cho ngày hôm sau).
