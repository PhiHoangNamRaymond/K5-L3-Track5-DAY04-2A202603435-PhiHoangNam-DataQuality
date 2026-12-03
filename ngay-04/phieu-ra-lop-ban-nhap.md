# Phiếu ra lớp · gợi ý trả lời, chưa nhận là đã nộp giấy

1. Ca PHE: hỏng tính đầy đủ vì các bản ghi dương tính không vào hết báo cáo. Pipeline có thể chạy xanh nếu chỉ kiểm lệnh chạy thành công/kiểu file, thiếu đối chiếu số bản ghi nguồn–đích và cảnh báo mất dữ liệu.
2. Train-serve skew là khác biệt giữa dữ liệu hoặc cách biến đổi đặc trưng lúc huấn luyện và lúc phục vụ. Với CaseCo, đề xuất 0 bản ghi đầu vào chấm điểm có trạng thái ngoài miền đã duyệt và 100% pipeline huấn luyện/phục vụ dùng cùng phiên bản quy tắc/đơn vị giá cước. Khi trượt, chặn lần chấm điểm và báo owner Vận hành; custodian đối chiếu phiên bản biến đổi. Kiểm cả tỷ lệ lỗi và đặc trưng đầu ra, không chỉ schema.
