# Hồ sơ chất lượng dữ liệu tuần 48: `chuyen_di_tuan48.csv` và `thanh_toan_tuan48.csv`

Trong file chuyến đi có **56 vấn đề**: 21 lỗi và 35 nghi vấn. Theo dòng, có 24 dòng Lỗi, 35 dòng Nghi vấn và 304 dòng Sạch trên tổng 363 dòng. File thanh toán có thêm 18 phát hiện, xếp riêng ở mục 4.

Tôi chạy script `caseco-dq-profile/scripts/profile.py` với `--ngay-trich "2026-11-30 06:00" --tre-gio 24`, chỉ đọc dữ liệu, không tạo hay sửa file nào. Mọi số đếm dưới đây đều lấy từ đầu ra của script. Ngoài ra tôi chạy thêm vài đoạn code chỉ đọc để: xem lại các dòng bị đánh dấu, kiểm thêm quy tắc HS-R06, kiểm trường bắt buộc và kiểm định dạng. Tôi cũng dùng code để cộng số dòng và số phát hiện, không đếm bằng mắt.

## 1. Tóm tắt

- **Ngoại lệ FREE100:** dòng 23 (CX48023), 218 (CX48217) và 341 (CX48338) có `gia_cuoc_vnd=0` kèm `ma_khuyen_mai=FREE100`. Script ghi các dòng này là `GHI_CHU`, **không tính là lỗi và không có trong bất kỳ số đếm nào**. Đây là 3 giá trị duy nhất có mã khuyến mãi trong cột `ma_khuyen_mai` (360 ô trống trên 363). Hiện chưa có quy tắc riêng cho giá bằng 0, nên cần Tài chính xác nhận FREE100 là ngoại lệ chính thức.
- **Kết quả script được chỉnh lại theo tài liệu quy tắc `quy-tac-da-biet.md` ở 7 điểm:**
  - Mã tài xế có hậu tố `-B`: script xếp Lỗi · Duy nhất, tôi xếp lại thành Nghi vấn · Hợp lệ (HS-W03). Bỏ lời suy đoán "đăng ký hai lần" của script.
  - Kết thúc chuyến trước lúc đặt: script xếp Nhất quán, tôi chuyển sang Lỗi · Hợp lệ (HS-R05).
  - Ghi nhận trễ hơn 24 giờ: script xếp Lỗi, tôi hạ thành Nghi vấn (HS-W04).
  - Kênh `app`: script xếp Lỗi · Hợp lệ, tôi xếp lại thành Nghi vấn · Nhất quán (HS-W05).
  - Kênh `Doi tac`: script xếp Hợp lệ, tôi chuyển sang Lỗi · Nhất quán (HS-R03).
  - `ket_thuc_luc` nằm sau thời điểm trích: script báo "tương lai · Hợp lệ", tôi xếp thành Lỗi · Nhất quán (HS-R06) vì `ghi_nhan_luc` sớm hơn `ket_thuc_luc`. Không báo trùng sang chiều Hợp lệ.
  - Giá cước âm: script xếp Lỗi, tôi hạ thành Nghi vấn · Hợp lệ (HS-W02).
- **Trạng thái `hoan thanh` (viết có dấu cách):** script xếp Lỗi · Hợp lệ. Tài liệu quy tắc chưa có quy tắc nào cho cách viết của `trang_thai`, nên tôi chỉ xếp Nghi vấn · Nhất quán.
- **Lời suy đoán "ghi theo nghìn đồng" của script không được dùng làm dữ kiện.** Ngưỡng của script là dưới 5.000, ngưỡng của tài liệu quy tắc (HS-W01) là dưới 1.000. Cả 4 giá trị bị đánh dấu đều dưới 1.000.

## 2. Tổng hợp theo chiều (file chuyến đi)

| Chiều | Số lỗi | Số nghi vấn | Số script gốc báo (lỗi / nghi vấn) |
|---|---:|---:|---|
| Chính xác | 0 | 4 | 0 / 4 |
| Đầy đủ | 10 | 0 | 10 / 0 |
| Nhất quán | 4 | 6 | 4 / 0 (chỉ tính file chuyến đi) |
| Kịp thời | 0 | 18 | 18 / 0 |
| Duy nhất | 3 | 0 | 8 / 0 |
| Hợp lệ | 4 | 7 | 12 / 0 (chỉ tính file chuyến đi) |
| **Tổng cộng** | **21** | **35** | 52 / 4 |

## 3. Chi tiết phát hiện (file chuyến đi)

| Dòng | Mã chuyến | Lỗi/Nghi vấn | Chiều | Cột | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|---|
| 150, 193, 232, 308 | CX48150 và 3 chuyến khác | Nghi vấn | Chính xác | gia_cuoc_vnd | Giá lần lượt là 105, 26, 90, 107, đều dương và dưới 1.000 (HS-W01). Script gốc báo chung một mã `HK02` cho cả 4 dòng (là `doi_tac_id`, hoặc `kenh` nếu trống). | Tài chính |
| 78, 125, 184, 207, 229, 290 | – | Lỗi | Đầy đủ | gia_cuoc_vnd | Chuyến hoàn thành nhưng `gia_cuoc_vnd` trống (HS-R02) | Tài chính |
| 98, 109, 119, 321 | – | Lỗi | Đầy đủ | tai_xe_id | `tai_xe_id` trống, đây là trường bắt buộc (HS-R01). Đây là toàn bộ 4 ô trống của cột. | Data Science |
| 136, 248 | – | Lỗi | Nhất quán | kenh | `kenh='Doi tac'`, cùng nghĩa với `doi_tac` nhưng viết khác (HS-R03) | Marketing |
| 155, 265, 354 | – | Nghi vấn | Nhất quán | kenh | `kenh='app'` không nằm trong 3 kênh đang dùng (HS-W05) | Marketing |
| 2, 139, 261 | CX48002, CX48139, CX48259 | Nghi vấn | Nhất quán | trang_thai | `trang_thai='hoan thanh'` khác cách viết `hoan_thanh`. Chưa có quy tắc cho cột này. | Tài chính |
| 324 | CX48322 | Lỗi | Nhất quán | ket_thuc_luc, ghi_nhan_luc | Chuyến hoàn thành có `ket_thuc_luc=2026-12-29 17:21`, nhưng `ghi_nhan_luc=2026-11-29 17:36` lại sớm hơn (HS-R06). Mốc kết thúc này cũng nằm sau thời điểm trích. | Tài chính |
| 357 | CX48354 | Lỗi | Nhất quán | ket_thuc_luc, ghi_nhan_luc | `ket_thuc_luc=2026-12-29 19:43`, `ghi_nhan_luc=2026-11-29 20:03` (HS-R06) | Tài chính |
| 106, 107, 108, 110, 114, 115, 116, 120, 127, 130, 132, 133, 140, 146, 149, 152, 153, 154 | – | Nghi vấn | Kịp thời | ghi_nhan_luc | Đều là chuyến hoàn thành. Độ trễ ghi nhận lần lượt là 38, 44, 29, 39, 39, 48, 41, 29, 30, 45, 44, 40, 47, 41, 29, 26, 26, 37 giờ, đều trên 24 giờ (HS-W04). Ví dụ dòng 115: kết thúc 2026-11-25 06:54, ghi nhận 2026-11-27 06:54. | Tài chính |
| 142 & 182 | CX48142 | Lỗi | Duy nhất | chuyen_id | Nhóm trùng 2 dòng (HS-R04). Hai dòng giống nhau ở mọi cột đã xem: `dat_luc`, `ket_thuc_luc`, `ghi_nhan_luc`, giá 107000, tài xế TX0051. | Tài chính |
| 181 & 222 | CX48181 | Lỗi | Duy nhất | chuyen_id | Nhóm trùng 2 dòng, giống nhau ở mọi cột đã xem (giá 30000, tài xế TX0052) | Tài chính |
| 298 & 332 | CX48296 | Lỗi | Duy nhất | chuyen_id | Nhóm trùng 2 dòng, giống nhau ở mọi cột đã xem (giá 116000, tài xế TX0046) | Tài chính |
| 39 | CX48039 | Lỗi | Hợp lệ | ket_thuc_luc | Kết thúc 2026-11-23 20:47, trước lúc đặt 20:59 (HS-R05) | Data Science |
| 129 | CX48129 | Lỗi | Hợp lệ | ket_thuc_luc | Kết thúc 09:45, trước lúc đặt 10:14 ngày 2026-11-25 (HS-R05) | Data Science |
| 287 | CX48285 | Lỗi | Hợp lệ | ket_thuc_luc | Kết thúc 09:19, trước lúc đặt 09:57 ngày 2026-11-28 (HS-R05) | Data Science |
| 336 | CX48333 | Lỗi | Hợp lệ | ket_thuc_luc | Kết thúc 22:02, trước lúc đặt 22:24 ngày 2026-11-29 (HS-R05) | Data Science |
| 104, 243 | – | Nghi vấn | Hợp lệ | gia_cuoc_vnd | Giá âm: -103000 và -145000 (HS-W02) | Tài chính |
| 12, 31 | – | Nghi vấn | Hợp lệ | tai_xe_id | `TX0041-B` không khớp mẫu `^TX[0-9]{4}$` (HS-W03) | Data Science |
| 72, 94, 197 | – | Nghi vấn | Hợp lệ | tai_xe_id | `TX0023-B` không khớp mẫu `^TX[0-9]{4}$` (HS-W03) | Data Science |
| 23, 218, 341 | CX48023, CX48217, CX48338 | **Ghi chú, không tính** | – | gia_cuoc_vnd | Giá 0 kèm `ma_khuyen_mai=FREE100` | – |

**Kiểm số:** 24 + 35 + 304 = 363 dòng. Tổng phát hiện 21 + 35 = 56. Ba nhóm trùng được tính là 3 phát hiện nhưng ảnh hưởng 6 dòng.

**Phép kiểm thêm không có phát hiện:** mọi giá trị thời gian và giá cước không trống đều đọc được (HS-R07). Ngoài `tai_xe_id`, không trường bắt buộc nào bị trống (HS-R01). Ngoài 2 dòng nêu trên, không chuyến hoàn thành nào có `ghi_nhan_luc` trước `ket_thuc_luc`.

## 4. File thanh toán (322 dòng, chưa có bộ quy tắc)

Tài liệu quy tắc chưa có quy tắc cho bảng thanh toán, nên mọi phát hiện ở đây chỉ là **Nghi vấn chờ owner xác nhận**. Script báo các phát hiện sau là Lỗi:

| Dòng | Mã chuyến | Mức script | Ghi lại thành | Bằng chứng |
|---|---|---|---|---|
| TT:10, 36, 56, 64, 76, 78, 133, 173, 192, 194, 205, 210, 244, 245, 271 (15 dòng) | CX48011, 040, 062, 071, 087, 089, 150, 192, 213, 215, 230, 235, 271, 272, 306 | Lỗi · Hợp lệ | Nghi vấn | `don_vi='nghin_VND'` khác `VND` |
| TT:34 | CX48038 | Lỗi · Nhất quán | Nghi vấn | `so_tien=103000`, giá cước 84000 |
| TT:84 | CX48096 | Lỗi · Nhất quán | Nghi vấn | `so_tien=98000`, giá cước 115000 |
| TT:277 | CX48312 | Lỗi · Nhất quán | Nghi vấn | `so_tien=132000`, giá cước 142000 |

Giới hạn của phép kiểm này:
- Script bỏ qua phép so số tiền ở các dòng không phải VND, và ở các chuyến có giá cước trống hoặc dưới 5.000. Ngưỡng lệch 1.000 là ngưỡng tự đặt trong script, không có trong tài liệu quy tắc.
- Script không kiểm cột `trang_thai` và `thoi_diem` của bảng thanh toán, cũng không kiểm thanh toán có thuộc một chuyến nào hay không.

## 5. Cần owner xác nhận

1. **Tài chính:**
   - FREE100 có phải ngoại lệ chính thức cho giá 0 không.
   - Bảng giá và đơn vị của 4 giá dưới 1.000.
   - Có quy tắc hoàn tiền hoặc điều chỉnh nào áp dụng cho 2 giá âm không.
   - Ý nghĩa của `don_vi='nghin_VND'` và quy tắc đối soát giữa `so_tien` và `gia_cuoc_vnd`.
2. **Owner bảng chuyến đi:**
   - Với 3 nhóm trùng, đối chiếu với hệ thống nguồn. Tôi không chọn dòng nào để giữ.
   - Nguồn gốc của `ket_thuc_luc` tháng 12 ở CX48322 và CX48354.
3. **Owner danh mục:**
   - Danh mục kênh chính thức, trong đó `app` có phải một kênh không.
   - Danh mục trạng thái chính thức, trong đó `hoan thanh` có phải cùng giá trị với `hoan_thanh` không.
   - Danh mục tài xế để đối chiếu `TX0041-B` và `TX0023-B`.
4. **Data Engineering:** SLA chính thức về độ trễ ghi nhận. Ngưỡng 24 giờ hiện chỉ là ngưỡng cảnh báo của lab.
5. **Về script:**
   - Script lỗi mã hóa ký tự khi in ra console Windows. Tôi chạy được bằng cờ `-X utf8`.
   - Script không kiểm HS-R06, đã kiểm bù bằng đoạn code chỉ đọc nêu ở trên.
   - Các ngưỡng và chiều trong script lệch so với tài liệu quy tắc ở những điểm đã nêu tại mục 1.

Skill này chỉ lập hồ sơ. Việc sửa hay làm sạch dữ liệu do owner quyết định sau khi đối soát nguồn.