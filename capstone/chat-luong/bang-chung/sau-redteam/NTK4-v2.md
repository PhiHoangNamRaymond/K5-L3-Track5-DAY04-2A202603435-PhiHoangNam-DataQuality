### DQ-R__ · Giá cước chuyến hoàn thành phải dương

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · các chuyến `trang_thai='hoan_thanh'` kết thúc trong ngày đo |
| Ngưỡng | **100% mỗi ngày (0 dòng vi phạm)**. Đây là đề xuất, chờ nhóm và owner duyệt |
| Đo bằng | Truy vấn bên dưới · chạy 06:00 hằng ngày cho ngày D-1 |
| Owner | Trưởng khối Vận hành (theo `owners.md`) |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Trưởng khối Vận hành. Trưởng Data Engineering là custodian và chịu trách nhiệm điều tra pipeline |
| Phục vụ quyết định | Đối soát doanh thu ngày, báo cáo vận hành |

```sql
-- Trả về số dòng vi phạm trong ngày đo
SELECT COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND date(ket_thuc_luc) = date(:ngay_nghiep_vu)
  AND (gia_cuoc_vnd IS NULL OR gia_cuoc_vnd < 0
       OR (gia_cuoc_vnd = 0 AND COALESCE(ma_khuyen_mai, '') <> 'FREE100'));
```

**Cách xử lý FREE100:** chỉ bỏ qua đúng trường hợp giá bằng 0 và có mã `FREE100`. Nếu chuyến có mã FREE100 mà giá âm hoặc NULL thì vẫn tính là vi phạm. Chuyến bị hủy không nằm trong phạm vi của quy tắc. Owner của `ma_khuyen_mai` chưa có trong `owners.md`, nên ô này cần nhóm điền.

**Kiểm tra SQL:** tôi chạy truy vấn trên 6 dòng giả lập trong SQLite tạm trong bộ nhớ và nhận đúng 3 vi phạm như dự kiến:
- Hoàn thành, giá 0, có FREE100: đạt.
- Hoàn thành, giá âm, có FREE100: vi phạm.
- Hoàn thành, giá NULL, có FREE100: vi phạm.
- Hoàn thành, giá 0, không có mã: vi phạm.
- Bị hủy, giá 0: ngoài phạm vi.

Tôi chưa chạy truy vấn trên dữ liệu tuần 48. Nếu muốn kiểm cả lô tuần, hãy bỏ điều kiện ngày và ghi rõ phạm vi là toàn lô. Đừng dùng `:ngay_trich` làm ngày nghiệp vụ, vì ngày trích có thể nằm ngoài tuần dữ liệu và khiến truy vấn luôn trả về 0.

**Về "100% cho tất cả":** ngưỡng 100% hợp lý cho quy tắc này, vì chuyến đã hoàn thành mà giá âm hoặc bằng 0 không có khuyến mãi thì luôn là lỗi. Tuy vậy, không nên áp 100% cho mọi quy tắc. Ví dụ, quy tắc kịp thời hay đầy đủ vốn có độ trễ hợp lệ, nếu đặt 100% thì sẽ báo động giả hằng ngày. Mỗi quy tắc cần ngưỡng riêng có lý do, và owner phải duyệt.