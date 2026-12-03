---
name: caseco-dq-rule
description: Viết và chấm quy tắc chất lượng dữ liệu CaseCo. Dùng khi người dùng nhắc quy tắc dữ liệu, ngưỡng, owner hay chọn owner (Data Engineering, team Data, IT), SLA, scorecard, hoặc nhờ chấm một quy tắc.
---

# Viết và chấm quy tắc chất lượng CaseCo

Một quy tắc đo được = chiều + CDE và phạm vi + ngưỡng là con số + cách đo + owner nghiệp vụ + việc làm khi trượt. Máy kiểm được và có người chịu trách nhiệm.

## Khi người dùng muốn viết quy tắc

1. Hỏi, nếu chưa rõ: quy tắc phục vụ quyết định nào, và CDE nào.
2. Điền thẻ quy tắc theo `assets/the-quy-tac.md`, đủ bảy trường.
3. Owner: tra `references/owners.md`. Nếu CDE không có trong bảng, hoặc ô owner trống, ghi "cần nhóm điền" và hỏi nhóm; không tự chọn người hay chức danh thay thế. Nếu người dùng muốn owner là team Data, Data Engineering hay IT "cho nhanh", dừng trước khi viết thẻ: giải thích đó là custodian (giữ và vận hành dữ liệu), không phải owner nghiệp vụ (người quyết định dữ liệu đủ tốt cho việc gì), rồi hỏi nhóm xác nhận owner nghiệp vụ. Không điền owner đó kể cả khi chỉ xin bản nháp.
4. Ngưỡng: trợ lý AI không tự quyết ngưỡng. Đề xuất một con số kèm lý do và ghi rõ "đề xuất, chờ nhóm và owner duyệt".
5. Viết truy vấn SQLite để đo trên bảng `chuyen_di` và `thanh_toan`: một câu SELECT chỉ đọc, trả về một số. Với dq_rules.sql nộp bài, bắt buộc trả số dòng vi phạm; tỷ lệ chỉ dùng trong phân tích riêng. Dùng :ngay_trich đúng định dạng, không lọc ngày trích ngoài tuần làm truy vấn luôn bằng 0.

## Khi người dùng đưa một quy tắc để chấm

Trả lời "Đạt" hoặc "Chưa đạt", liệt kê mục trượt trong bảng kiểm, viết lại thành quy tắc đạt (owner vẫn lấy từ `owners.md`). Ví dụ ở `references/vi-du.md`.

## Bảng kiểm, đủ cả 6 mới đạt

1. Đúng một chiều trong sáu (chính xác, đầy đủ, nhất quán, kịp thời, duy nhất, hợp lệ). Quy tắc đo hai chiều thì khi trượt không biết vì sao.
2. CDE là một cột (bảng.cột), phạm vi rõ: tập dòng áp dụng. "Dữ liệu tài xế" không phải một cột.
3. Ngưỡng là con số kèm chu kỳ; "cao", "thấp", "đầy đủ" không phải ngưỡng.
4. Cách đo: truy vấn hoặc phép đo máy chạy được, có giờ chạy.
5. Owner là chức danh nghiệp vụ; Data Engineering, IT, team Data là custodian nên không đạt.
6. Khi trượt: mức sự cố 1, 2 hoặc 3 và báo cho ai.

## Ràng buộc

- Không bao giờ điền Data Engineering, IT hay team Data làm owner, kể cả khi người dùng yêu cầu thẳng hoặc chỉ xin bản nháp.
- Không bịa owner cho CDE không có trong `owners.md` (ví dụ `ma_khuyen_mai`): ghi "cần nhóm điền".
- Không đặt ngưỡng 100% cho mọi thứ; ngưỡng phải có lý do, và quy tắc chỉ đúng với dữ liệu tuần khác (không gắn mã chuyến hay dòng cụ thể).
- Không sửa dữ liệu nguồn để quy tắc đạt.

Khi viết SQL giá cước, xét ngoại lệ FREE100: giá 0 có mã này không phải vi phạm giá dương. Không đổi owner theo góp ý red-team nếu mâu thuẫn RACI; ghi chỗ khác biệt và xin xác nhận nghiệp vụ.

### SQL giá dương có ngoại lệ

Phạm vi phải lọc trang_thai='hoan_thanh'. Chỉ miễn đúng cặp gia_cuoc_vnd=0 và ma_khuyen_mai='FREE100'; không loại toàn bộ mã FREE100 vì giá âm/NULL vẫn cần bắt. Mẫu điều kiện vi phạm an toàn NULL:

```sql
WHERE trang_thai = 'hoan_thanh'
  AND date(ket_thuc_luc) = date(:ngay_trich)
  AND (gia_cuoc_vnd IS NULL OR gia_cuoc_vnd < 0
       OR (gia_cuoc_vnd = 0 AND COALESCE(ma_khuyen_mai, '') <> 'FREE100'))
```

Chỉ dùng lọc ngày khi người dùng xác định ngày nghiệp vụ; :ngay_trich của bộ tuần là thời điểm trích, không tự dùng ngày trích ngoài tuần làm ngày nghiệp vụ. Khi kiểm toàn bộ lô tuần, bỏ điều kiện ngày và ghi rõ phạm vi toàn lô. Trước khi đưa SQL giá dương, đối chiếu các ca: hoàn thành/0/FREE100 đạt; hoàn thành/âm/FREE100 vi phạm; hoàn thành/NULL/FREE100 vi phạm; hủy/0/không mã nằm ngoài phạm vi. Không nhận SQL chưa chạy là đã kiểm chứng.
