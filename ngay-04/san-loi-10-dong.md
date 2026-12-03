# Phiếu săn lỗi · 10 dòng · Chu trình 1 · Nhóm Phí Hoàng Nam

> File: `du-lieu/chuyen_di_10_dong.csv`. Làm theo cặp trong 8 phút, rồi đổi phiếu với cặp bên cạnh để chấm chéo.
> Mỗi dòng ghi đúng một trong ba chữ: **Lỗi** (chắc chắn sai theo một quy tắc đã biết), **Nghi vấn** (bất thường, cần nghiệp vụ xác nhận), **Sạch**.
> Dòng Lỗi hoặc Nghi vấn ghi một trong sáu chiều: Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất, Hợp lệ. Bằng chứng là cột và giá trị cụ thể, không viết "trông lạ".
> Cột "Phe thấy đau nhất" ghi Marketing, Tài chính hoặc Data Science: lỗi này làm hỏng quyết định của ai.

| Dòng | Chuyến | Lỗi hay nghi vấn | Chiều | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|
| 1 | CX1001 | Sạch | _ | Không phát hiện bất thường | _ |
| 2 | CX1002 | Lỗi | Đầy đủ | gia_cuoc_vnd bị trống trong khi trang_thai=hoan_thanh | 	Tài chính |
| 3 | CX1003 | Lỗi | Nhất quán | kenh="Doi tac" không đồng nhất với kenh="doi_tac" ở các dòng khác | Marketing |
| 4 | CX1004 | Lỗi  | Hợp lệ | ket_thuc_luc=2026-11-22 08:05 trước dat_luc=2026-11-22 08:20. Thời lượng âm 15 phút | Data Science |
| 5 | CX1005 | Nghi vấn | Kịp thời | ket_thuc_luc=2026-11-22 09:01, nhưng ghi_nhan_luc=2026-11-25 10:15, chậm 3 ngày 1 giờ 14 phút | 	Tài chính |
| 6 | CX1005 | Lỗi | Duy nhất | chuyen_id=CX1005 trùng với dòng 5. Các giá trị giống nhau ngoại trừ ghi_nhan_luc | 	Tài chính |
| 7 | CX1007 | Nghi vấn | Chính xác | gia_cuoc_vnd=47, giá cước 47 đồng bất thường so với các chuyến khác | 	Tài chính |
| 8 | CX1008 | Nghi vấn | Hợp lệ | tai_xe_id=TX0023-B khác cấu trúc mã TX + 4 chữ số của các tài xế còn lại | Data Science |
| 9 | CX1009 | Lỗi | Nhất quán | trang_thai=hoan_thanh, nhưng ket_thuc_luc=2026-12-22 09:05 sau ghi_nhan_luc=2026-11-22 09:06 gần một tháng | Data Science |
| 10 | CX1010 | Nghi vấn | Hợp lệ | gia_cuoc_vnd=-45000, giá cước âm, cần xác nhận có phải khoản hoàn tiền hoặc điều chỉnh giao dịch không | 	Tài chính |

**Cặp chấm chéo là:** NTK
**Một dòng hai cặp ghi khác nhau, và nhóm chốt thế nào:** Dòng 8 — mình ghi | 8 | CX1008 | Nghi vấn | Hợp lệ | tai_xe_id=TX0023-B khác cấu trúc mã TX + 4 chữ số của các tài xế còn lại | Data Science |, NTK ghi | 8 | CX1008 | Lỗi | Duy nhất | `tai_xe_id="TX0023-B"` cùng một người với `TX0023` (dòng 2) nhưng có hai mã; phụ: sai định dạng `TX`+4 số (Hợp lệ) | Data Science |; chốt dòng 8 vì lệch cả mức lẫn chiều
