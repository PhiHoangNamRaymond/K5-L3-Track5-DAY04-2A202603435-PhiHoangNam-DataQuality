# Hợp đồng chất lượng · bản đề xuất lab

**Bên cung cấp:** Ứng dụng chuyến đi và hệ thống thanh toán CaseCo.
**Bên sử dụng:** Data Engineering, Phân tích kinh doanh, Khoa học dữ liệu.
**Owner hợp đồng (chức danh):** Trưởng khối Vận hành cho chuyến đi; Trưởng khối Tài chính cho thanh toán, theo owners.md; thanh toán còn chờ nhóm xác nhận.

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | INTEGER nullable theo trạng thái | VND, không nghìn VND | >=0; bắt buộc khi hoàn thành; 0 FREE100 hợp lệ; 0<giá<5000 cần đối soát | DQ-R01 DQ-R02 DQ-R13 | completeness accuracy conformity |
| chuyen_di.trang_thai | TEXT NOT NULL | mã chuẩn | hoan_thanh, huy; bổ sung miền phải báo trước | DQ-R03 DQ-R04 | completeness consistency |
| chuyen_di.tai_xe_id | TEXT | TX và 4 chữ số, mẫu cần xác nhận | bắt buộc ở chuyến hoàn thành; khác mẫu chỉ cảnh báo | DQ-R05 DQ-R06 | completeness conformity |
| chuyen_di.kenh | TEXT NOT NULL | mã chuẩn | ung_dung, doi_tac, doanh_nghiep | DQ-R07 | consistency |
| thanh_toan.so_tien | INTEGER | VND | >=0 khi thành công; lệch giá tối đa 1000 VND theo giả định thu đủ | DQ-R09 DQ-R17 | consistency conformity |
| thanh_toan.don_vi | TEXT NOT NULL | mã tiền tệ | VND | DQ-R08 | conformity |

## Thay đổi và vi phạm

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 14
**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Owner CDE trong owners.md duyệt chính sách chặn; custodian thực thi quy tắc trước công bố, lưu lô thô và thông báo owner. Bản này là đề xuất, chưa ký kết.
**dbt contract có bắt được đổi đơn vị không:** Không nếu chỉ kiểm tên và kiểu: 47 và 47000 đều là INTEGER. Cần kiểm miền don_vi (R08), đối soát giá (R09) và kiểm độ lớn (R02, nghi vấn). Không coi heuristic giá nhỏ là chứng cứ giá thật.
