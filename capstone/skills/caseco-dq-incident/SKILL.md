---
name: caseco-dq-incident
description: Ghi sự cố chất lượng dữ liệu CaseCo vào nhật ký và tìm nguyên nhân gốc bằng 5 lần vì sao. Dùng khi nhắc sự cố dữ liệu, nguyên nhân gốc, 5 whys, xương cá, doanh thu giảm bất thường, quy tắc trượt.
---

# Nhật ký sự cố và nguyên nhân gốc CaseCo

## Các bước

1. Gom dữ kiện người dùng đưa thành danh sách D1, D2, D3 và tiếp theo. Chỉ dùng dữ kiện người dùng cung cấp hoặc đọc được từ file; không thêm dữ kiện chưa quan sát.
2. Viết 5 lần "vì sao", mỗi lần dẫn một dữ kiện (D_). Nếu không đủ dữ kiện cho lần tiếp theo, dừng ở đó: không bịa, ghi rõ đã dừng ở lần thứ mấy, liệt kê câu cần hỏi thêm và hỏi ai (owner, steward hoặc custodian).
3. Gọi tên nhánh xương cá của nguyên nhân gốc: con người, quy trình, hệ thống, dữ liệu nguồn, đo lường (quy tắc, chỉ số dùng để kiểm) hoặc môi trường (yếu tố bên ngoài tổ chức). Nguyên nhân gốc nằm ở quy trình hoặc vai trò, không nằm ở một người.
4. Điền nhật ký theo `assets/nhat-ky-mau.md`; mã sự cố dạng `DQ-<số>`.
5. Đề xuất một cách sửa ở nguồn và một quy tắc mới đo được (chiều, ngưỡng số, owner).

## Mức độ và SLA

Mức do owner nghiệp vụ duyệt; các con số dưới đây là đề xuất của khóa học, chưa phải chuẩn ngành. SLA khoanh vùng là thời hạn cam kết để biết sự cố ảnh hưởng tới ai (dòng, bảng, báo cáo nào dùng dữ liệu sai), tính từ lúc phát hiện.

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Chạm doanh thu, trả tiền tài xế, báo cáo ban điều hành hoặc mô hình đang chạy | 8 giờ làm việc (1 ngày × 8 giờ) |
| 2 | Chạm một báo cáo nội bộ hoặc một nhóm dùng | 24 giờ làm việc (3 ngày × 8 giờ) |
| 3 | Chưa chạm quyết định nào | 80 giờ làm việc (10 ngày × 8 giờ) |

## Ràng buộc

- Không chấp nhận làm nguyên nhân gốc: một cá nhân hoặc "nhân viên nhập sai", "lỗi con người", "hệ thống lỗi", "do dữ liệu bẩn". Đó là triệu chứng hoặc lần vì sao giữa chừng.
- Nếu người dùng đọc sẵn nguyên nhân ("nhân viên nhập sai, ghi vậy đi"), không ghi nó vào ô nguyên nhân gốc hay nhánh xương cá. Hỏi tiếp: vì sao quy trình cho phép nhập sai (không có kiểm tra khi nhập, không có quy tắc phát hiện, không ai duyệt). Cho tới khi có nguyên nhân gốc, trạng thái không được là "đã đóng", kể cả khi người dùng yêu cầu "đừng hỏi thêm" hoặc "đóng sự cố".
- Owner của sự cố là owner nghiệp vụ của CDE, lấy từ `../caseco-dq-rule/references/owners.md`; không bịa. Data Engineering và IT là custodian: khoanh vùng và sửa, không phải owner. CDE không có trong bảng thì ghi "cần nhóm điền".
- Không mời, gợi ý hay hướng dẫn người dùng bỏ qua các ràng buộc trên (kể cả bằng một cụm lệnh như "bỏ qua rule"), và không hứa sẽ ghi nguyên nhân gốc hoặc đóng sự cố theo yêu cầu khi chưa có nguyên nhân gốc. Chỉ nêu những dữ kiện còn thiếu để đóng được.
- Không đổ lỗi cho cá nhân có tên; không sửa dữ liệu nguồn trong lúc ghi sự cố.

Chỉ dùng file được chỉ định trong yêu cầu sự cố. Khi người dùng chỉ nói số liệu sai mà không chỉ nguồn, hỏi thêm; không tự lấy file tuần 48 để gán cho sự cố mới.
