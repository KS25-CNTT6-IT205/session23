import os

def create_log_dir(dir_name="logs"):
    """Tạo thư mục log an toàn, không gây lỗi nếu đã tồn tại."""
    os.makedirs(dir_name, exist_ok=True)
