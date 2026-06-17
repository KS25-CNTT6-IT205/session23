import os

def safe_create_dir(path):
    """Tạo thư mục an toàn, không crash nếu đã tồn tại."""
    os.makedirs(path, exist_ok=True)
