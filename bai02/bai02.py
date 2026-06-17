from datetime import * # Gây ô nhiễm không gian tên (Name collision)
import os
import math

# Danh sách tệp tin truyền về từ phòng hậu kỳ
raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, # Hợp lệ
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Sai ngày (Tháng 6 chỉ có 30 ngày -> ValueError)
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} # Hợp lệ
]

# Code xử lý dồn cục, đặt tên biến tối nghĩa
for f in raw_files:
    # 1. Tính số khối ổ đĩa chiếm dụng (Làm tròn lên)
    # Dev cũ tính sai logic do không biết dùng hàm làm tròn chuẩn của math
    blocks = int(f["size_bytes"] / 4096) + 1 
    
    # 2. Phân loại và tạo thư mục lưu trữ
    # Sẽ sập nguồn với lỗi FileExistsError ở vòng lặp thứ 2 khi thư mục 'media_vault' đã tồn tại
    os.mkdir("media_vault")
    
    # 3. Ép kiểu thời gian để kiểm tra điều kiện dọn dẹp (Lỗi crash nằm ở đây)
    up_date = datetime.strptime(f["upload_at"], "%Y-%m-%d")
    print(f"File: {f['filename']} -> Chiếm {blocks} blocks. Ngày up: {up_date}")


# (1):
# câu 1: nếu dùng import * thì toàn bộ modul trong datetime sẽ được đưa vào file này, không biết một tên là biến tự định nghĩa hay là class/hàm từ datetime
# gây xung đột với biến global nếu đã tồn tại một biến time = 120 thì sẽ bị ghi đè bởi class datetime.time gây sai dữ liệu, sai logic ngầm khó phát hiện

# câu 2: os.makedirs() với exist_ok=True là lựa chọn tối ưu để tạo thư mục lồng nhau, thay thế cho os.mkdir() vốn chỉ tạo được một cấp và dễ gây lỗi.

# câu 3: 

# rikkei_media/
# │
# ├── core/                         # Package xử lý nghiệp vụ chính
# │   ├── __init__.py
# │   ├── geo_calculator.py         # Hàm tính khoảng cách giữa tọa độ
# │   ├── time_estimator.py         # Hàm dự đoán ETA, deadline
# │   └── shipment.py               # Định nghĩa lớp Shipment, quản lý dữ liệu
# │
# ├── utils/                        # Package tiện ích phụ trợ
# │   ├── __init__.py
# │   ├── file_helper.py            # Hàm tạo thư mục log an toàn
# │   ├── logger.py                 # Ghi log ra file hoặc console
# │   └── config.py                 # Cấu hình chung (ví dụ: tốc độ xe mặc định)
# │
# ├── data/                         # Lưu trữ dữ liệu giả lập hoặc file CSV
# │   ├── __init__.py
# │   └── shipments_sample.json     # Dữ liệu mẫu các chuyến xe
# │
# ├── tests/                        # Unit test cho từng module
# │   ├── __init__.py
# │   ├── test_geo_calculator.py
# │   ├── test_time_estimator.py
# │   └── test_file_helper.py
# │
# ├── main.py                       # Điểm vào ứng dụng, xử lý luồng chính
# │
# ├── requirements.txt              # Liệt kê thư viện cần thiết
# └── README.md                     # Tài liệu mô tả dự án
# 