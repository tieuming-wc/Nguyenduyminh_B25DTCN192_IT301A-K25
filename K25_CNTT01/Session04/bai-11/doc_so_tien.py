"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    # Trường hợp cơ sở: chuỗi rỗng hoặc 1 ký tự
    if digits == "":
        return None
    if len(digits) == 1:
        return DIGITS.index(digits) if digits in DIGITS else None
    # Phần ghép: bỏ ký tự cuối, kiểm tra hợp lệ rồi nhân 10 cộng chữ số cuối
    last = digits[-1]
    if last not in DIGITS:
        return None
    prefix = digits_value(digits[:-1])
    if prefix is None:
        return None
    return prefix * 10 + DIGITS.index(last)


def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    s = text.strip()
    if s.endswith("đ"):
        s = s[:-1].strip()
    if not s:
        return None
    if "." in s:
        groups = s.split(".")
        if not (1 <= len(groups[0]) <= 3):
            return None
        for group in groups[1:]:
            if len(group) != 3:
                return None
        raw = "".join(groups)
    else:
        raw = s
    return digits_value(raw)


def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    # Trường hợp cơ sở: danh sách rỗng
    if not texts:
        return 0, 0
    # Phần ghép: xử lý phần tử đầu rồi cộng dồn với kết quả phần còn lại
    rest_total, rest_invalid = total_amounts(texts[1:])
    amount = parse_amount(texts[0])
    if amount is None:
        return rest_total, rest_invalid + 1
    return rest_total + amount, rest_invalid


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
