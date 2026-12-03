# Bài viết cá nhân · bản nháp Codex để người học đọc và chỉnh

Tôi chọn báo cáo doanh thu theo kênh của CaseCo, dùng để phân bổ ngân sách và đánh giá đối tác. CDE là thanh_toan.so_tien vì sai số tiền có thể làm đổi quyết định đầu tư cho từng kênh.

Ba quy tắc đề xuất: (1) Hợp lệ: 0 thanh toán thành công có số tiền trống, sai kiểu hoặc âm mỗi lô; đo bằng DQ-R17. (2) Nhất quán: với chuyến tham chiếu duy nhất và giá từ 5.000 VND, 0 thanh toán thành công VND lệch giá quá 1.000 VND; đo bằng DQ-R09. (3) Kịp thời: 100% khoản thanh toán thành công có thời điểm giao dịch trong 0–24 giờ sau kết thúc chuyến. Đo mỗi lô trên chuyến hoàn thành bằng JOIN mã chuyến duy nhất, tính 24 × (julianday(thanh_toan.thoi_diem) − julianday(chuyen_di.ket_thuc_luc)); đếm dòng thiếu thời điểm hoặc ngoài khoảng. Đây là độ trễ thanh toán, không phải độ trễ vào kho; mã đo: scripts/do_quy_tac_ca_nhan.py. Owner cả ba là Trưởng khối Tài chính theo bảng owner hiện có, còn chờ xác nhận nghiệp vụ. Khi trượt, chặn công bố báo cáo liên quan, mở sự cố mức 1 và khoanh vùng trong 8 giờ làm việc; giữ nguyên dữ liệu để đối soát.

Theo quy tắc 1-10-100, tôi ước lượng 10.000 VND kiểm tra một lô ở nguồn, 100.000 VND sửa và đối soát sau khi vào kho, 1.000.000 VND xử lý quyết định ngân sách sai. Đây là giả định minh họa, không phải chi phí đã đo.

Tuần 48 có thanh toán ghi đơn vị nghìn VND nhưng pipeline vẫn cộng so_tien như VND. Schema hợp lệ không đảm bảo ý nghĩa đúng. Cần kiểm cả đơn vị và đối soát nghiệp vụ trước khi báo cáo được dùng ra quyết định.
