Tôi đã dùng skill `caseco-dq-rule` và lấy owner từ `references/owners.md`.

**Về "100% cho tất cả":** skill không cho đặt 100% cho mọi quy tắc, vì ngưỡng nào cũng phải có lý do riêng. Riêng quy tắc giá dương này thì 100% có lý do: chuyến hoàn thành mà giá ≤ 0 không có cách giải thích nào khác, trừ ngoại lệ FREE100 đã loại ra. Đây là đề xuất, chờ nhóm và owner duyệt.

### DQ-R__ · Giá cước dương

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến kết thúc trong ngày `:ngay_trich`, trừ chuyến có mã FREE100 |
| Ngưỡng | 100% mỗi ngày, tức 0 dòng vi phạm (đề xuất, chờ nhóm và owner duyệt) |
| Đo bằng | Truy vấn SQLite bên dưới · chạy lúc 06:00 hằng ngày (đề xuất) |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Trưởng khối Vận hành; Trưởng Data Engineering (custodian) điều tra pipeline |
| Phục vụ quyết định | Đối soát doanh thu và tính thu nhập tài xế mỗi ngày |

```sql
SELECT COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE date(ket_thuc_luc) = :ngay_trich          -- 'YYYY-MM-DD'
  AND (gia_cuoc_vnd IS NULL OR gia_cuoc_vnd <= 0)
  AND COALESCE(ma_khuyen_mai, '') <> 'FREE100';
```

**Cách xử lý FREE100:**
- Chuyến giá 0 có mã FREE100 là miễn phí hợp lệ, không tính là vi phạm, nên điều kiện `<> 'FREE100'` loại nó ra.
- Nếu giá **âm** mà có FREE100 thì nên tính là vi phạm. Khi đó đổi điều kiện thành `NOT (gia_cuoc_vnd = 0 AND ma_khuyen_mai = 'FREE100')`.
- Cột `ma_khuyen_mai` không có trong `owners.md`, nên owner của cột này **cần nhóm điền**.

**Cần nhóm kiểm tra:**
- Tôi chưa xem schema. Tên cột `ket_thuc_luc` và `ma_khuyen_mai` cùng định dạng ngày của `:ngay_trich` là giả định.
- Truy vấn chưa được chạy, nên chưa có số vi phạm thực tế.
- Nếu `:ngay_trich` nằm ngoài tuần dữ liệu thì truy vấn luôn trả 0.
- Có thể cần lọc thêm `trang_thai` (ví dụ chỉ lấy chuyến hoàn thành) nếu chuyến bị hủy được phép có giá 0.