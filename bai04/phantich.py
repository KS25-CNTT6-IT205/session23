# """
# PHẦN 1: PHÂN TÍCH THIẾT KẾ MODULE VÀ HÀM

# 1. Các Module:
# - Tên module: data.students
#   + Vai trò: Chứa dữ liệu danh sách sinh viên ban đầu.
# - Tên module: utils.score_utils
#   + Vai trò: Xử lý logic tính toán và phân loại điểm.
#   + Các hàm chính: calculate_average, classify_student.
# - Tên module: utils.string_utils
#   + Vai trò: Xử lý và chuẩn hóa chuỗi dữ liệu (tên sinh viên).
#   + Các hàm chính: normalize_student_names.
# - Tên module: utils.random_utils
#   + Vai trò: Sinh dữ liệu ngẫu nhiên (mã bài tập).
#   + Các hàm chính: generate_assignment_code.
#   + Kiểu import: import random, string (module chuẩn).
# - Tên module: reports.report_generator
#   + Vai trò: Hiển thị danh sách và xuất báo cáo học tập.
#   + Các hàm chính: display_student_scores, export_learning_report.
#   + Kiểu import: from utils import score_utils, import colorama (third-party).

# 2. Phân Tích Hàm Nghiệp Vụ:
# - Tên hàm: calculate_average(scores)
#   + Input: List các điểm (có thể chứa dữ liệu rác, chuỗi).
#   + Output: Điểm trung bình (float) hoặc 0.0 nếu không có điểm hợp lệ.
#   + Module: utils.score_utils
#   + Luồng xử lý: Lọc lấy các giá trị là số (int/float) -> Tính tổng -> Chia độ dài list. Nếu list rỗng, trả về 0.

# - Tên hàm: classify_student(average)
#   + Input: Điểm trung bình (float).
#   + Output: Chuỗi xếp loại học lực (Giỏi/Khá/Trung bình/Yếu).
#   + Module: utils.score_utils
#   + Luồng xử lý: Dùng if-elif-else đối chiếu điểm với các mốc >=8.0, >=6.5, >=5.0, <5.0.

# - Tên hàm: display_student_scores(records)
#   + Input: Danh sách từ điển sinh viên.
#   + Output: In ra màn hình danh sách và ĐTB.
#   + Module: reports.report_generator
#   + Luồng xử lý: Kiểm tra danh sách rỗng -> Lặp qua từng sinh viên -> Gọi calculate_average -> Gọi classify_student -> In kết quả format.

# - Tên hàm: normalize_student_names(records)
#   + Input: Danh sách từ điển sinh viên.
#   + Output: Không có (Cập nhật trực tiếp trên records).
#   + Module: utils.string_utils
#   + Luồng xử lý: Lặp qua sinh viên -> split() chuỗi tên để loại bỏ khoảng trắng thừa -> join() lại -> dùng title() để viết hoa chữ đầu.

# - Tên hàm: generate_assignment_code()
#   + Input: Không có.
#   + Output: Chuỗi mã bài tập.
#   + Module: utils.random_utils
#   + Luồng xử lý: Lấy ngẫu nhiên 4 ký tự từ tập hợp (A-Z và 0-9) -> Ghép vào chuỗi "PY-".

# - Tên hàm: export_learning_report(records)
#   + Input: Danh sách sinh viên.
#   + Output: File txt được tạo và in log ra console.
#   + Module: reports.report_generator
#   + Luồng xử lý: Kiểm tra danh sách rỗng -> Đếm tổng -> Tính ĐTB từng sinh viên -> Đếm số đạt/yếu -> Ghi ra file learning_report.txt kèm datetime -> Dùng colorama in thông báo thành công.

# - Tên hàm: main()
#   + Input: Không có.
#   + Output: Menu điều hướng.
#   + Module: main.py
#   + Luồng xử lý: Dùng while True -> In menu -> try-except ValueError để lấy lựa chọn -> Gọi hàm tương ứng từ các package.
# """