# Charter quản trị dữ liệu CaseCo · v0 · Nhóm …

> Charter này lớn dần qua 13 ngày. Ngày 4 bắt buộc mục "Lineage và chất lượng dữ liệu" (mốc trước buổi Ngày 5). Mục "Glossary & catalog" chép từ repo Ngày 3. Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép bảng RACI nhóm làm ở Ngày 2 vào đây ở Ngày 12.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

- Owner chương trình chất lượng dữ liệu (chức danh): Trưởng khối Vận hành
- CDE trọng yếu và số quy tắc: gia_cuoc_vnd 3, trang_thai 2, tai_xe_id 2, kenh 1, so_tien 2, don_vi 1; bổ trợ chuyen_id 1, ket_thuc_luc 3, ghi_nhan_luc 2, dat_luc 1 (18 tổng cộng).
- Mức sự cố 1/2/3 và SLA khoanh vùng: 8/24/80 giờ làm việc tương ứng 1/3/10 ngày làm việc với 8 giờ/ngày; đồng hồ dừng ngoài giờ làm việc. Bản đề xuất, chưa phê duyệt. Xem `capstone/chat-luong/sla.csv`.
- Chặn mọi quy tắc trừ DQ-R02/R06/R12 chỉ cảnh báo vì ngưỡng/mẫu quan sát cần đối soát. Chặn bảo vệ doanh thu và thưởng, không xóa bản ghi nguồn.
- Lineage cột và thay đổi nguồn nguy hiểm nhất: `capstone/chat-luong/lineage-cot.md`; đổi VND sang nghìn VND vẫn cùng kiểu integer.
- Hợp đồng với bên cung cấp: 14 ngày báo trước thay đổi kiểu, đơn vị, miền trạng thái; xem `capstone/chat-luong/hop-dong-chat-luong.md`.
- Chi phí 1-10-100 CaseCo: giả định 10.000 VND kiểm một lô ở nguồn, 100.000 VND đối soát lại trong kho, 1.000.000 VND xử lý chốt thưởng sai; là ước lượng minh họa, không phải chi phí thực tế đã đo.
- Nháp AI được duyệt: Codex ghi nguồn; owner xác nhận ngưỡng/ý nghĩa và nhóm đối chiếu bằng chứng SQL trước áp dụng. Skill incident không đóng sự cố khi chưa đủ dữ kiện. Chưa ghi nhận phê duyệt ở lần hoàn thiện này.
- Nhịp rà: chạy mỗi ngày 06:00 và trước bước 4 thứ Hai 07:00; rà ngưỡng mỗi tuần, kiểm thử hồi quy khi nguồn đổi hợp đồng.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.
