import os

def safe_create_dir(path):
    """Khởi tạo thư mục lưu trữ an toàn, không văng lỗi nếu đã tồn tại."""
    try:
        os.makedirs(path, exist_ok=True)
    except Exception as error:
        print(f"[LỖI HỆ THỐNG] Không thể tạo thư mục {path}: {error}")