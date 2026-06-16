from datetime import datetime

def parse_and_inspect_date(date_str):
    """
    Kiểm tra và ép kiểu chuỗi ngày tháng.
    Trả về (datetime_obj, None) nếu hợp lệ.
    Trả về (None, error_message) nếu lỗi.
    """
    try:
        valid_date = datetime.strptime(date_str, "%Y-%m-%d")
        return valid_date, None
    except ValueError:
        return None, f"Định dạng ngày upload '{date_str}' không tồn tại"