import inspect
from doc_so_tien import digits_value, parse_amount, total_amounts


def check_digits():
    if digits_value("2024") != 2024 or digits_value("7") != 7 or digits_value("007") != 7:
        return "sai số hợp lệ"
    if digits_value("") is not None or digits_value("12a3") is not None or digits_value("-5") is not None:
        return "chuỗi lỗi phải ra None"
    return None


def check_valid():
    if parse_amount("50000") != 50000 or parse_amount("1.234.567đ") != 1234567 or parse_amount(" 20.000 đ ") != 20000 or parse_amount("0") != 0:
        return "sai số tiền hợp lệ"
    return None


def check_groups():
    for bad in ("1.23.456", ".500", "1.000.", "1234.567", "1..000"):
        if parse_amount(bad) is not None:
            return f"{bad!r} phải là None"
    return None


def check_invalid():
    for bad in ("12a", "", "đ", "   ", "-5.000", "5,000"):
        if parse_amount(bad) is not None:
            return f"{bad!r} phải là None"
    return None


def check_total():
    if total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]) != (1205500, 1) or total_amounts([]) != (0, 0):
        return "tổng hóa đơn sai"
    return None


def check_style():
    for f in (digits_value, total_amounts):
        src = inspect.getsource(f)
        for w in ("for ", "while ", "int(", "isdigit", "sum("):
            if w in src:
                return f"{f.__name__} không được dùng {w.strip()}"
    return None


CHECKS = [
    ("digits_value", check_digits),
    ("số tiền hợp lệ", check_valid),
    ("nhóm chữ số sai", check_groups),
    ("ký tự lạ, chuỗi rỗng", check_invalid),
    ("tổng hóa đơn chia nhóm", check_total),
    ("đệ quy, không dùng int()", check_style),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            err = check()
            if err is None:
                print("ĐẠT      |", name)
                passed += 1
            else:
                print("CHƯA ĐẠT |", name, "-", err)
        except Exception as error:
            print("LỖI      |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
