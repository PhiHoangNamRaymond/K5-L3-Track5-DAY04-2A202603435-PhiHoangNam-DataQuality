# Lineage cấp cột · pipeline gốc CaseCo

Đọc trực tiếp bốn file SQL gốc; không sửa pipeline để che lỗi. COUNT(*) đếm dòng, không có một cột giá trị trực tiếp duy nhất; cạnh JOIN/FILTER/GROUP_BY ghi ảnh hưởng tới số dòng.

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.chuyen_id | chuyen_di.chuyen_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.chuyen_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.tai_xe_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.ket_thuc_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_thanh_toan.chuyen_id | thanh_toan.chuyen_id | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.don_vi | thanh_toan.don_vi | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.ket_thuc_luc | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |

## Phân tích tác động

**Thay đổi:** Một phần thanh toán dùng `nghin_VND` nhưng pipeline vẫn SUM(so_tien), không đọc don_vi.
**Cột hạ nguồn bị ảnh hưởng:** thanh_toan.so_tien → stg_thanh_toan.so_tien → doanh_thu_theo_kenh.doanh_thu_vnd; don_vi không có cạnh chuyển đổi vào doanh thu, chính là lỗ hổng ngữ nghĩa. Trạng thái viết `hoan thanh` bị FILTER bước 1 loại, giảm so_chuyen và doanh_thu_vnd; mã chuyến trùng có thể nhân hàng JOIN.
**Báo cho:** Trưởng khối Tài chính, Trưởng khối Vận hành, Giám đốc Kinh doanh, Steward dữ liệu chuyến đi, Trưởng Data Engineering.
**Chặn, cảnh báo hay cách ly:** chặn công bố doanh thu khi DQ-R08/DQ-R09 trượt; giữ dữ liệu thô để đối soát, không nhân tiền tự động.
**Vì sao:** Số tiền vẫn là integer nên pipeline chạy được nhưng cộng khác đơn vị; thiếu chứng cứ để tự sửa nguồn.

## Chất lượng cho mô hình

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** gia_tb_vnd giảm bởi giá cực nhỏ hoặc âm; trang_thai viết sai làm bỏ giá khỏi AVG; tai_xe_id trống bị FILTER loại, mã -B tách nhóm (chưa chứng minh là cùng người); trùng chuyến làm tăng so_chuyen_dat. ty_le_huy có thể bị pha loãng bởi dòng hoàn thành trùng; chiều thay đổi thực tế cần đối soát từng tài xế. Ngày kết thúc tương lai đẩy chuyen_cuoi_luc lên.
**Lệch giữa lúc huấn luyện và lúc chạy:** Huấn luyện trên dữ liệu chuẩn VND/trạng thái chuẩn, phục vụ trên luồng đổi đơn vị hoặc mã trạng thái sẽ tạo đặc trưng khác dù schema giống. Áp dụng cùng hợp đồng, cùng SQL biến đổi và phiên bản ngưỡng ở cả hai; so tỷ lệ vi phạm trước mỗi lần chấm điểm, ngưỡng 0 cho lỗi chặn, không dùng kết quả tuần này làm chuẩn sạch.
**Quy tắc nào của nhóm nên chạy trước bước 4:** DQ-R01–R07, DQ-R10–R16, DQ-R18; R02/R06/R12 cảnh báo cần owner quyết định trước thưởng. R08/R09/R17 bảo vệ doanh thu, không có cạnh thanh_toan → dac_trung_tai_xe trong pipeline hiện tại.
