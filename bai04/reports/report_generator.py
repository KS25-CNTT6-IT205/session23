import datetime # Module chuẩn 
from utils.score_utils import calculate_average, classify_student # Import từ khóa from
import colorama as cr # Import as alias (third-party module)

# Khởi tạo colorama
cr.init(autoreset=True)

def display_student_scores(records):
    print("----- DANH SÁCH ĐIỂM SINH VIÊN -----")
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    for idx, student in enumerate(records, start=1):
        avg = calculate_average(student["scores"])
        classification = classify_student(avg)
        print(f"{idx}. [{student['student_id']}] {student['name']} "
                f"| Điểm: {student['scores']} | ĐTB: {avg:.2f} - {classification}")
    print("---------------------------------")

def export_learning_report(records):
    print("----- XUẤT BÁO CÁO HỌC TẬP -----")
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed = 0
    failed = 0

    for student in records:
        avg = calculate_average(student["scores"])
        if avg >= 5.0:
            passed += 1
        else:
            failed += 1

    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed}")
    print(f"Số sinh viên cần cải thiện: {failed}")

    # Ghi file
    filename = "learning_report.txt"
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"BÁO CÁO HỌC TẬP - {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write("="*40 + "\n")
            file.write(f"Tổng số sinh viên: {total_students}\n")
            file.write(f"Số sinh viên đạt yêu cầu: {passed}\n")
            file.write(f"Số sinh viên cần cải thiện: {failed}\n")
        
        # Sử dụng colorama để in thông báo thành công màu Xanh Lá
        print(cr.Fore.GREEN + f">> Đã xuất báo cáo ra file {filename}")
    except Exception as e:
        print(cr.Fore.RED + f"❌ Lỗi khi ghi file: {e}")