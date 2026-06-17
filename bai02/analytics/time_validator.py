import datetime

def parse_and_inspect_date(date_str):
    """Parse ngày tháng, cảnh báo nếu dữ liệu không hợp lệ."""
    try:
        return datetime.datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print(f"⚠️ Warning: Invalid date '{date_str}'")
        return None
