# Nhật ký sự cố · bản nháp Codex 03/12/2026

### DQ-1 · Thanh toán khác đơn vị đi vào tổng doanh thu

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | DQ-R08, xem kết quả thực thi trong `capstone/chat-luong/bang-chung/luat-tuan48.txt` |
| Phát hiện lúc, bởi | 03/12/2026, Codex đọc dữ liệu và chạy SQL; không nhận là sự cố đã được nhóm ghi ở chặng 2 trước đây |
| Mức độ | 1 · đề xuất vì chạm báo cáo doanh thu |
| Owner | Trưởng khối Tài chính |
| SLA | 8 giờ làm việc khoanh vùng, đề xuất; chưa có xác nhận owner |
| Ảnh hưởng | doanh_thu_theo_kenh.doanh_thu_vnd có nguy cơ cộng khác đơn vị; không ảnh hưởng trực tiếp bảng đặc trưng ở bước 4 |
| Trạng thái | Đã xác minh cơ chế trong pipeline lab bằng thí nghiệm đối chứng; chưa đóng, chờ sửa và owner nghiệm thu |

**Dữ kiện:** D1: CSV tuần 48 có don_vi=nghin_VND (DQ-R08 báo 15 dòng, xem luat-tuan48.txt). D2: 02_stg_thanh_toan.sql chép nguyên so_tien và don_vi, chỉ WHERE trang_thai=thanh_cong. D3: 03_doanh_thu_theo_kenh.sql SUM(t.so_tien), không xét đơn vị. D4: labkit/dulieu.py nạp so_tien INTEGER; kiểu không mã hóa đơn vị. D5: đường chạy bốn bước SQL gốc không có bước kiểm hợp đồng đơn vị trước công bố bảng doanh_thu_theo_kenh. D6: thí nghiệm nhân tạo đối chứng scripts/kiem_thu_co_che_su_co.py trên chính SQL gốc: cùng giá trị kinh tế 47.000 VND, bản 47000/VND cho doanh thu 47000; chỉ đổi biểu diễn sang 47/nghin_VND cho doanh thu 47 dù pipeline vẫn thành công. R08 lần lượt báo 0 và 1. Log: capstone/chat-luong/bang-chung/co-che-su-co.txt. D6 là fixture nhân tạo, không mạo nhận log producer thật.

**5 lần vì sao**

1. Vì sao báo cáo có thể ghi sai doanh thu VND? Nó cộng trực tiếp số 47 vào cột doanh_thu_vnd dù bản ghi thí nghiệm biểu diễn 47 nghìn VND, không dùng đơn vị để diễn giải giá trị (D3, D6).
2. Vì sao SUM nhận số 47 chưa được kiểm hoặc chuyển đơn vị? Giá trị so_tien được chép nguyên từ nguồn sang staging, không có phép chuẩn hóa giữa hai bước (D2, D3).
3. Vì sao bản ghi khác đơn vị vẫn qua staging? Điều kiện nhận bản ghi chỉ kiểm trạng thái thanh_cong, không kiểm don_vi=VND; cả hai bản đối chứng đều có cùng trạng thái hợp lệ (D2, D6).
4. Vì sao việc nạp kiểu dữ liệu không ngăn bản ghi đó? Cả 47 và 47000 đều là INTEGER hợp lệ; schema nạp không mang ràng buộc về ý nghĩa đơn vị (D4, D6).
5. Vì sao sai khác ngữ nghĩa vẫn tới bảng dùng cho quyết định? Quy trình pipeline được cung cấp chỉ chạy các bước biến đổi và tổng hợp, thiếu cổng kiểm hợp đồng đơn vị giữa nạp và công bố; R08 chứng minh có thể phát hiện trước công bố nhưng chưa được gắn vào đường chạy gốc (D5, D6).

**Nguyên nhân gốc:** Trong phạm vi pipeline lab đã kiểm chứng: quy trình nạp–staging–tổng hợp thiếu bước kiểm hợp đồng đơn vị và chặn trước công bố; chỉ lọc trạng thái/kiểm kiểu không bảo vệ ý nghĩa VND. Không kết luận ai đã đổi producer, ai duyệt hay vì sao tổ chức thiếu bước kiểm; các câu đó chưa có dữ kiện.
**Nhánh xương cá:** quy trình và đo lường.
**Sửa ở nguồn:** Bên thanh toán xuất thống nhất VND theo hợp đồng sau đối soát; custodian đề xuất thêm cổng R08 trước bước tổng hợp/công bố, owner Tài chính duyệt chính sách. Không tự nhân 1000 cho CSV tuần 48; bảo toàn bằng chứng.
**Quy tắc mới:** DQ-R08: 0 dòng don_vi khác VND mỗi lô, chặn công bố; R09 đối soát số tiền trên các dòng đủ điều kiện. Thí nghiệm D6 xác nhận R08 không báo bản sạch và phát hiện bản đổi đơn vị.
**Cần hỏi thêm:** Owner Tài chính xác nhận giá trị đối soát và miền đơn vị; custodian cung cấp lịch sử producer, log phát hành, thời điểm lô bắt đầu đổi đơn vị và sơ đồ vận hành thực tế để xác định nguyên nhân ngoài phạm vi SQL. Chỉ đóng sự cố sau sửa nguồn, nghiệm thu cổng kiểm và đối soát toàn bộ lô ảnh hưởng.
