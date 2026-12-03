# Bàn giao DataQuality · 03/12/2026

Project chính là thư mục DataQuality; DataQuality-phong-thu chỉ là workspace kiểm thử. Không chỉnh dữ liệu nguồn, không sửa script chấm và không thay quản trị AGENTS.md.

## Đã hoàn thiện

- 18 SELECT chỉ đọc, đủ sáu chiều, có đối soát hai bảng; 18 thẻ quy tắc và 18 dòng SLA khớp owner/hành động/mức độ.
- 30 cạnh lineage từ bốn SQL gốc, có FILTER/JOIN/CONDITIONAL; phân tích tác động tới doanh thu và đặc trưng ML.
- Hợp đồng sáu cột, charter chín ý Ngày 4, đánh giá trưởng thành chất lượng dữ liệu có dẫn file.
- Nhật ký DQ-1 chỉ kết luận điều đã quan sát, dừng vì sao khi thiếu dữ kiện; cập nhật ba skill và ghi nguồn Codex/chưa có phê duyệt.
- Sửa check_setup.py truyền `-X utf8` cho tiến trình Python cô lập `-I` trên Windows (cờ -I bỏ qua PYTHONUTF8); setup đã chạy đạt.
- Hồi quy 54 ca cài lỗi trên ba tuần khác mã/ngày, ba bộ sạch đều 0; kiểm ranh giới dung sai 1.000 VND, FREE100 và JOIN có chuyến trùng.

## Kết quả và giới hạn kiểm tra

`capstone/chat-luong/bang-chung/` chứa log setup, pipeline, quy tắc, hồi quy, replay profile, labkit và SHA256 nguồn. Lệnh chạy: `python scripts/kiem_thu_quy_tac.py`, `python -m labkit --ngay-5` (Windows bật PYTHONUTF8=1).

Quy tắc R03/R15/R17/R18 trả 0 trên tuần 48 vì không có ca tương ứng, đã kiểm bằng fixture cài lỗi. Số dòng các quy tắc có thể chồng nhau; không cộng thành số bản ghi duy nhất. Heuristic giá nhỏ và mẫu mã tài xế là nghi vấn, không phải chứng cứ giá trị đúng. Kiểm thử fixture không thay thế bộ tuần ẩn của coach.

## Trạng thái hoàn tất

Đã nhận và tích hợp phiếu NTK; P2, R3 và chặng 4 đã chạy bằng các phiên Claude CLI mới, lưu trace/model/session trong bang-chung/kiem-thu-cuoi. Cả labkit cuối buổi và --ngay-5 đều in Sẵn sàng nộp. Setup và hồi quy đều đạt; nguồn CSV/pipeline giữ nguyên.

Model mới claude-opus-5-5 khác Sonnet trong log cũ; prompt P2-v2 và chặng4-v2 giống nhau, có thời điểm trích và ngưỡng rõ ràng. Chặng 4 bắt 13 loại theo cách nhóm script, 0 báo sai FREE100. Không xem khác biệt model/ngưỡng là thử nghiệm kiểm soát hoàn toàn. Lượt truyền prompt lỗi được giữ trong E:/AI-Workspace/test-artifacts/day04-final, không dùng làm bằng chứng đạt.

Có bản nháp bài viết cá nhân và phiếu ra lớp ở ngay-04/; người học cần đọc/chỉnh thành lời của mình. Không nhận là đã nộp giấy/LMS. Ngưỡng và SLA là đề xuất lab, chưa giả mạo phê duyệt nghiệp vụ. Các mục charter ngoài Ngày 4 giữ theo phạm vi bài. Chưa commit/push Git hay nộp LMS; trạng thái Sẵn sàng nộp là kiểm tra hình thức, không thay chấm rubric hoặc bộ tuần ẩn.

Hai phiên P2-v2/chặng4-v2 diễn giải 53/56 phát hiện: khác ở 3 trạng thái hoan thanh, một phiên chỉ ghi ngoài quy tắc, phiên kia thêm Nghi vấn Nhất quán. Không nhận hai phần diễn giải là giống hệt nhau. 13 loại là phép nhóm đầu ra script gốc, không phải tuyên bố độ chính xác 100% của model.


Bản nâng mốc 90: xem TU-CHAM-90.md; đã kiểm thử lại bốn thẻ NTK, sửa ngoại lệ FREE100 chính xác, bổ sung 5 whys bằng thí nghiệm cơ chế pipeline và phép đo bài cá nhân. Điểm dự kiến 90/100 Lab 4, chờ coach đối chiếu đáp án.
