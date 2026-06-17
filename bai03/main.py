from core.logistics import show_flight_schedule
from core.manager import add_new_flight
from utils.time_helper import calculate_eta
from utils.file_helper import create_folder

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

while True:
    print("===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Hiển thị lịch trình và Thống kê hậu cần")
    print("2. Tiếp nhận chuyến bay mới")
    print("3. Tính thời gian hạ cánh dự kiến (ETA)")
    print("4. Khởi tạo thư mục lưu trữ log hệ thống")
    print("5. Thoát chương trình")
    print("==================================================")

    try:
        choice = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("❌ Lựa chọn không hợp lệ! Vui lòng nhập số từ 1-5.")
        continue

    if choice == 1:
        show_flight_schedule(flights)
    elif choice == 2:
        add_new_flight(flights)
    elif choice == 3:
        flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
        flight = next((f for f in flights if f["flight_id"] == flight_id), None)
        if flight:
            eta = calculate_eta(flight["depart_time"], flight["duration_min"])
            print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
            print(f"-> Chuyến bay {flight_id} cất cánh lúc: {flight['depart_time']}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta}")
        else:
            print("❌ Không tìm thấy chuyến bay!")
    elif choice == 4:
        create_folder("aviation_logs")
    elif choice == 5:
        print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
        break
    else:
        print("❌ Lựa chọn không hợp lệ! Vui lòng nhập số từ 1-5.")
