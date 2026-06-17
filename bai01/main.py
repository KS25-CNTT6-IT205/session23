from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta
import datetime

shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542,
     "to_lat": 10.8231, "to_lon": 106.6297,
     "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"},
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542,
     "to_lat": 16.0544, "to_lon": 108.2022,
     "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"},
]

# Tạo thư mục logs an toàn
create_log_dir("logs")

for s in shipments:
    distance_km = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
    eta = predict_eta(s["depart"], distance_km)

    deadline = datetime.datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")

    status = "✅ Đúng hạn" if eta <= deadline else "⚠️ Nguy cơ trễ hẹn"

    print(f"Xe {s['id']} - KC: {distance_km:.2f}km - ETA: {eta} - {status}")
