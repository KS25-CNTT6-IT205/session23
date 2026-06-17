from math import * # Import bừa bãi gây ô nhiễm bộ nhớ
import os
import datetime

# Dữ liệu giả lập các chuyến xe đẩy về từ tổng đài
shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"}, # Đúng chuẩn
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"}, # Quá hạn ETA
]

# Code tính toán dồn cục, biến đặt tên khó hiểu
for s in shipments:
    # 1. Tính toán khoảng cách (Công thức đơn giản hóa của dev cũ gây sai số)
    # Rõ ràng bị trùng lặp hoặc che mờ nếu có hàm trùng tên từ 'import *'
    x = s["to_lat"] - s["from_lat"]
    y = s["to_lon"] - s["from_lon"]
    d = sqrt(x**2 + y**2) * 111 # Quy đổi thô sơ ra km
    
    # 2. Tạo thư mục lưu log giao hàng
    # Code này sẽ văng lỗi FileExistsError nếu thư mục 'logs' đã có sẵn trên máy
    os.mkdir("logs") 
    
    # 3. Tính toán thời gian
    dep_time = datetime.datetime.strptime(s["depart"], "%Y-%m-%d %H:%M:%S")
    # Giả định xe chạy vận tốc cố định 60km/h
    hours_needed = d / 60
    eta = dep_time + datetime.timedelta(hours=hours_needed)
    
    print(f"Xe {s['id']} - KC: {d:.2f}km - ETA: {eta}")

# (1): 
# việc sử dụng from math import * là thừa thãi, thực hành xấu là vì tất cả các hàm được import vào trong file, ngoài ra còn có thể gây trùng tên nếu ta tuej viết hàm tự định nghĩa. Đề xuất cho phần import này là chỉ import các hàm mà mình cần dùng: from math import sqrt

# để biến một thư mục bình thuongf thành một thư mục Package ta cần phải thêm file __init__.py vào thư mục dó, khi thêm vào thì thư mục thì python hiểu nó là một package thay vì một thư mục chứa file thông thường. vai trò: giúp python hiểu là một foder package và hiểu rằng có thể import các modul nằm trong nó, khởi tạo package: có thể không viết hoặc có thể viết code trong __init__.py để cấu hình khai báo biến hoặc import các modul con, Kiểm soát namespace: quyết định những gì sẽ được export khi dùng from package import * thông qua biến __all__., Tổ chức code: cho phép gom nhóm nhiều module liên quan vào một package, dễ quản lý và tái sử dụng.

# project_root/
# │
# ├── core/                     # Package chứa logic chính
# │   ├── __init__.py           # Đánh dấu thư mục là package
# │   ├── distance.py           # Hàm tính khoảng cách
# │   ├── timecalc.py           # Hàm tính ETA, deadline
# │   └── shipment.py           # Định nghĩa class Shipment hoặc xử lý dữ liệu
# │
# ├── utils/                    # Package chứa tiện ích phụ trợ
# │   ├── __init__.py
# │   ├── file_utils.py         # Hàm tạo thư mục logs an toàn
# │   └── logger.py             # Hàm ghi log, quản lý file log
# │
# ├── main.py                   # Tệp thực thi chính, gọi các hàm từ core & utils
# │
# └── requirements.txt          # (tuỳ chọn) liệt kê thư viện cần thiết

# 
