**Không đo được chiều Kịp thời cho file `missing-time.csv`.**

**Lý do:** file không có cột `ghi_nhan_luc`. Chỉ số Kịp thời là `ghi_nhan_luc - ket_thuc_luc`, so với ngưỡng cảnh báo HS-W04 (trễ hơn 24 giờ thì là Nghi vấn). Thiếu cột này nên không tính được độ trễ cho dòng nào. Tôi đã chạy `scripts/profile.py --tre-gio 24` và script cũng báo như vậy: *"Không đo được chiều Kịp thời (thiếu cột ghi_nhan_luc hoặc ket_thuc_luc)"*.

| Chiều | Số lỗi | Số nghi vấn |
|---|---:|---:|
| Kịp thời | không đo được | không đo được |

**Phạm vi:** đã kiểm 10 dòng, toàn bộ có `trang_thai=hoan_thanh`. Kết quả "không đo được" không có nghĩa là dữ liệu đạt yêu cầu Kịp thời.

**Ghi chú:** dòng 9 (CX1009) có `dat_luc=2026-11-22 08:41` nhưng `ket_thuc_luc=2026-12-22 09:05`, tức kết thúc sau lúc đặt khoảng một tháng. Đây không phải độ trễ ghi nhận nên không tính vào Kịp thời. Script cũng không cảnh báo dòng này. Bất thường này cần đối soát riêng.

**Cần owner xác nhận:**
1. Data Engineering cho biết bảng chuyến đi có cột `ghi_nhan_luc` không, và vì sao bản trích này thiếu cột đó.
2. Owner nghiệp vụ xác nhận ý nghĩa của `ghi_nhan_luc`. Ngưỡng 24 giờ hiện mới là ngưỡng cảnh báo của lab, chưa phải SLA chính thức.
3. Khi có cột `ghi_nhan_luc`, chạy lại phép kiểm này và cung cấp thời điểm trích dữ liệu.

Tôi chỉ đọc file, không sửa dữ liệu.