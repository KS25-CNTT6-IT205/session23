def normalize_student_names(records):
    print("----- CHUẨN HÓA TÊN SINH VIÊN -----")
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    for student in records:
        clean_name = " ".join(student["name"])
        student["name"] = clean_name
        print(f"{student['student_id']}: {student['name']}")
    
    print("Đã chuẩn hóa toàn bộ tên sinh viên.")