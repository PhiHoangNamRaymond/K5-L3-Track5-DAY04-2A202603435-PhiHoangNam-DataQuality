# Quy tắc chất lượng CDE · Phí Hoàng Nam

Nguồn nháp: Codex, ngày 03/12/2026. Chưa có bằng chứng nhóm/owner duyệt các ngưỡng mới. Áp dụng trên toàn lô tuần được nạp, không lọc nhầm ngày trích (ngoài tuần). Mỗi SELECT trả số dòng vi phạm, không phải tỷ lệ. Ngưỡng đề xuất: 0 dòng vi phạm mỗi lô; cảnh báo cũng cần đối soát, không mặc định là lỗi chắc chắn.

### DQ-R01 · Giá cước bắt buộc

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến hoàn thành |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R01; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; giá cước bắt buộc bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R02 · Đối soát giá nhỏ

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · giá dương dưới 5.000 VND |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R02; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 24 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; đối soát giá nhỏ bảo vệ đầu vào quyết định |

Chỉ là nghi vấn cần đối soát; không chứng minh giá sai hay tự nhân 1.000. Giá 0 có FREE100 hợp lệ.

**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** cảnh báo

### DQ-R03 · Trạng thái bắt buộc

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.trang_thai` · toàn bộ lô |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R03; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; trạng thái bắt buộc bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R04 · Biểu diễn trạng thái chuẩn

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` · trạng thái có giá trị |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R04; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; biểu diễn trạng thái chuẩn bảo vệ đầu vào quyết định |

Miền đề xuất của lab; bổ sung trạng thái mới qua hợp đồng, không tự sửa giá trị.

**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R05 · Tài xế bắt buộc

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · chuyến hoàn thành |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R05; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; tài xế bắt buộc bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R06 · Định dạng mã tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · mã có giá trị |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R06; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 24 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; định dạng mã tài xế bảo vệ đầu vào quyết định |

Mẫu quan sát, chưa có danh mục đối soát; hậu tố -B không đủ chứng minh một người đăng ký hai lần.

**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** cảnh báo

### DQ-R07 · Danh mục kênh chuẩn

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.kenh` · toàn bộ lô |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R07; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; danh mục kênh chuẩn bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R08 · Đơn vị thanh toán

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.don_vi` · mọi thanh toán |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R08; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Tài chính, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; đơn vị thanh toán bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R09 · Đối soát thanh toán và giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.so_tien` · thanh toán thành công VND có đúng một chuyến tham chiếu và giá >=5.000 |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R09; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Tài chính, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; đối soát thanh toán và giá cước bảo vệ đầu vào quyết định |

Giả định một lần thu đủ cho mỗi chuyến, dung sai 1.000 VND; không đối soát nhóm trùng để tránh nhân bản JOIN. Không quy đổi đơn vị chưa duyệt.

**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R10 · Mã chuyến duy nhất

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · mọi dòng có mã |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R10; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; mã chuyến duy nhất bảo vệ đầu vào quyết định |

Đếm tất cả dòng thuộc nhóm trùng; không chọn bản giữ lại.

**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R11 · Thứ tự thời gian

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · hai thời điểm đọc được |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R11; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; thứ tự thời gian bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R12 · Ghi nhận trong 24 giờ

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · chuyến hoàn thành, hai thời điểm đọc được |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R12; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 24 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; ghi nhận trong 24 giờ bảo vệ đầu vào quyết định |

24 giờ theo tham chiếu skill; không dùng mặc định 2 giờ của script mẫu.

**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** cảnh báo

### DQ-R13 · Giá cước không âm và đúng kiểu

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · giá có giá trị |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R13; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; giá cước không âm và đúng kiểu bảo vệ đầu vào quyết định |

Giá 0 không vi phạm; hoàn tiền cần luồng riêng trong hợp đồng đề xuất.

**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R14 · Không có chuyến kết thúc ở tương lai

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · thời điểm kết thúc đọc được |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R14; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; không có chuyến kết thúc ở tương lai bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R15 · Thời điểm kết thúc bắt buộc

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · chuyến hoàn thành |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R15; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; thời điểm kết thúc bắt buộc bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R16 · Ghi nhận không trước hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · chuyến hoàn thành, hai thời điểm đọc được |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R16; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; ghi nhận không trước hoàn thành bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R17 · Số tiền thanh toán hợp lệ

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.so_tien` · thanh toán thành công |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R17; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Tài chính, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; số tiền thanh toán hợp lệ bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

### DQ-R18 · Thời điểm đặt đúng định dạng

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.dat_luc` · toàn bộ lô |
| Ngưỡng | 0 dòng vi phạm mỗi lô, đề xuất chờ owner duyệt |
| Đo bằng | `dq_rules.sql` DQ-R18; 06:00 mỗi ngày, trước công bố và 07:00 thứ Hai trước chấm điểm |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Vận hành, Steward dữ liệu chuyến đi và Trưởng Data Engineering; khoanh vùng trong 8 giờ làm việc |
| Phục vụ quyết định | Chốt doanh thu theo kênh và thưởng tài xế; thời điểm đặt đúng định dạng bảo vệ đầu vào quyết định |



**Nguồn:** Codex; chưa có chỉnh sửa/phê duyệt của nhóm được ghi nhận.
**Hành động khi trượt:** chặn

## Quy tắc 0 vi phạm trên tuần 48

DQ-R03, DQ-R15, DQ-R17, DQ-R18 là kiểm tra phòng ngừa; lô hiện tại không có điều kiện tương ứng. Không xóa chúng để chạy xanh. `scripts/kiem_thu_quy_tac.py` cài lỗi độc lập và xác nhận cả bốn bắt được lỗi ở ba tháng khác nhau.
