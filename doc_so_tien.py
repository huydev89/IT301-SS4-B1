DIGITS = "0123456789"


def digits_value(digits):
    if digits == "" or digits[-1] not in DIGITS:
        return None
    val = DIGITS.index(digits[-1])
    if len(digits) == 1:
        return val
    truoc = digits_value(digits[:-1])
    if truoc is None:
        return None
    return truoc * 10 + val


def parse_amount(text):
    s = text.strip()
    if s.endswith("đ"):
        s = s[:-1].strip()
    if "." not in s:
        return digits_value(s)
    parts = s.split(".")
    if len(parts[0]) < 1 or len(parts[0]) > 3:
        return None
    for p in parts[1:]:
        if len(p) != 3:
            return None
    return digits_value("".join(parts))


def total_amounts(texts):
    if not texts:
        return 0, 0
    tong, loi = total_amounts(texts[1:])
    val = parse_amount(texts[0])
    if val is None:
        return tong, loi + 1
    return tong + val, loi


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
