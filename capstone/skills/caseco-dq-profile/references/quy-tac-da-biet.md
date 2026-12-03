# Quy tắc CaseCo — bảng chuyến đi

## Phạm vi và căn cứ

Bộ quy tắc này là bản đề xuất vận hành cho Chu trình 1 của lab, được xây dựng từ phiếu săn lỗi và các cột của bảng chuyến đi. Chưa có data dictionary, SLA hay văn bản xác nhận của owner trong tài liệu được cung cấp. Các quy tắc nhóm A được áp dụng như quy tắc của bài lab để kiểm thử; không khẳng định đây là quy tắc chính thức của doanh nghiệp. Nhóm B chỉ là cảnh báo Nghi vấn. Nếu có quy tắc chính thức khác, ưu tiên quy tắc chính thức và nêu rõ sự khác biệt.

## A. Quy tắc vận hành của lab

| Mã | Cột | Điều kiện kiểm tra | Kết luận khi vi phạm |
|---|---|---|---|
| HS-R01 | `chuyen_id`, `tai_xe_id`, `kenh`, `trang_thai`, `dat_luc` | Các trường này được coi là bắt buộc trong bảng chuyến đi của lab. | Lỗi · Đầy đủ |
| HS-R02 | `trang_thai`, `ket_thuc_luc`, `gia_cuoc_vnd` | Khi `trang_thai=hoan_thanh`, phải có cả thời điểm kết thúc và giá cước. | Lỗi · Đầy đủ |
| HS-R03 | `kenh` | Cách viết chuẩn đang sử dụng là `ung_dung`, `doi_tac`, `doanh_nghiep`. Nếu nhận diện được cùng ý nghĩa nhưng khác chữ hoa/thường, dấu cách hoặc dấu gạch dưới so với giá trị chuẩn, báo lỗi cách biểu diễn. | Lỗi · Nhất quán |
| HS-R04 | `chuyen_id` | Mỗi chuyến có một dòng trong bảng chuyến đi của lab (không phải bảng lịch sử). Mã xuất hiện từ hai lần trở lên là nhóm trùng. | Lỗi · Duy nhất |
| HS-R05 | `dat_luc`, `ket_thuc_luc` | Nếu có đủ hai thời điểm hợp lệ, `ket_thuc_luc` phải lớn hơn hoặc bằng `dat_luc`. | Lỗi · Hợp lệ |
| HS-R06 | `trang_thai`, `ket_thuc_luc`, `ghi_nhan_luc` | Khi `trang_thai=hoan_thanh` và có đủ hai thời điểm hợp lệ, `ghi_nhan_luc` phải lớn hơn hoặc bằng `ket_thuc_luc`. | Lỗi · Nhất quán |
| HS-R07 | `gia_cuoc_vnd`, `dat_luc`, `ket_thuc_luc`, `ghi_nhan_luc` | Giá cước không trống phải đọc được dưới dạng số hữu hạn; thời điểm không trống phải đọc được dưới dạng ngày giờ lịch hợp lệ (định dạng mẫu `YYYY-MM-DD HH:mm`). | Lỗi · Hợp lệ |

Trong phạm vi lab, `ghi_nhan_luc` được hiểu là thời điểm bản ghi với trạng thái hiện tại được ghi nhận vào hệ thống; với chuyến hoàn thành, đây là thời điểm ghi nhận bản ghi đã hoàn thành. Đây là giả định ngữ nghĩa cần owner xác nhận khi triển khai thực tế.

## B. Ngưỡng cảnh báo và quy tắc chưa xác nhận

| Mã | Cột | Điều kiện cảnh báo | Kết luận |
|---|---|---|---|
| HS-W01 | `gia_cuoc_vnd` | Giá cước lớn hơn 0 và nhỏ hơn 1.000 VND. Cần đối soát giá và đơn vị. | Nghi vấn · Chính xác |
| HS-W02 | `gia_cuoc_vnd` | Giá cước nhỏ hơn 0. Cần xác nhận quy tắc hoàn tiền hoặc điều chỉnh giao dịch. | Nghi vấn · Hợp lệ |
| HS-W03 | `tai_xe_id` | Mã không khớp mẫu quan sát `^TX[0-9]{4}$`. Cần đối chiếu danh mục tài xế. | Nghi vấn · Hợp lệ |
| HS-W04 | `trang_thai`, `ket_thuc_luc`, `ghi_nhan_luc` | Chuyến hoàn thành có độ trễ ghi nhận lớn hơn 24 giờ kể từ thời điểm kết thúc. | Nghi vấn · Kịp thời |
| HS-W05 | `kenh` | Giá trị không nhận diện được là một trong ba kênh đang sử dụng; chưa có danh mục chính thức đầy đủ. Không áp dụng nếu đã báo HS-R03 cho cùng giá trị. | Nghi vấn · Nhất quán |

Ngưỡng 1.000 VND và 24 giờ là ngưỡng cảnh báo đề xuất để kiểm thử, không phải giá tối thiểu hay SLA được owner xác nhận. Mẫu mã tài xế cũng chỉ là mẫu quan sát. Không suy diễn giá đúng, mã đúng hoặc quy tắc hoàn tiền từ cảnh báo. Chưa biết đầy đủ danh mục trạng thái ngoài `hoan_thanh`, nên không tự kết luận trạng thái khác là lỗi. Giá bằng 0 chưa có quy tắc riêng.

## C. Cách áp dụng và đếm

- Kiểm tra thiếu dữ liệu trước, sau đó kiểu và định dạng, rồi mới so sánh giá trị. Không báo sai kiểu chỉ vì trường bị trống; không tính thời lượng hay độ trễ từ giá trị không đọc được.
- Nếu `ghi_nhan_luc` trước `ket_thuc_luc` ở chuyến hoàn thành, báo HS-R06, không báo thêm HS-W04 cho cùng hiện tượng.
- Báo một phát hiện HS-R04 cho mỗi nhóm trùng và liệt kê tất cả số dòng liên quan. Tất cả dòng trong nhóm là Lỗi; nếu một dòng có nghi vấn khác, ghi nhận thêm nghi vấn đó riêng. Không tự chọn dòng giữ lại.
- Đếm số dòng theo trạng thái ưu tiên Lỗi > Nghi vấn > Sạch; đếm số phát hiện theo từng chiều riêng biệt. Không bỏ qua phát hiện vì dòng đã có lỗi khác.
- Bảng thanh toán và tài xế chưa có bộ quy tắc cụ thể. Chỉ kiểm theo schema và quy tắc được cung cấp cho bảng đó; nêu các giới hạn và yêu cầu owner bổ sung.
- Không đưa mã chuyến cụ thể hay kết quả kỳ vọng của bộ dữ liệu kiểm thử vào quy tắc phát hiện.
