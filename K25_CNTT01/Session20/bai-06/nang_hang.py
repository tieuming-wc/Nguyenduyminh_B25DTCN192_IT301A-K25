"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS.

    Ví dụ: "  BẠCH   kim " -> "Bạch kim". Sai -> ValueError.
    """
    # Chuẩn hóa khoảng trắng: xóa thừa, ghép lại bằng một dấu cách
    normalized = " ".join(text.strip().split())
    # Tra bảng TIERS theo kiểu không phân biệt hoa thường (O(1) với dict, nhưng dùng vòng lặp để trả tên chuẩn)
    for tier in TIERS:
        if normalized.lower() == tier.lower():
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ.

    Hàm không gọi input() hay print(). Tất cả lỗi đều ném ValueError với thông báo chuẩn.
    """
    # 1. Kiểm tra mã hành khách: VN và 4 chữ số (không phân biệt hoa thường)
    code = code.strip().upper()
    if len(code) != 6 or code[:2] != "VN" or not code[2:].isdigit():
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    # 2. Kiểm tra trùng mã trong danh sách chờ
    for p in waitlist:
        if p[0] == code:
            raise ValueError(f"Hành khách đã trong danh sách chờ: {code}")

    # 3. Kiểm tra tên không được để trống
    name = name.strip()
    if not name:
        raise ValueError("Tên hành khách không được để trống")

    # 4. Kiểm tra hạng thẻ (dùng check_tier)
    tier = check_tier(tier_text)

    # 5. Kiểm tra điểm tích lũy: số nguyên từ 0 đến 10000000
    try:
        points = int(points_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    if points < 0 or points > 10000000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    # 6. Kiểm tra giờ check-in: dạng HH:MM
    time_val = time_text.strip()
    if not (len(time_val) == 5 and time_val[2] == ":" and time_val[:2].isdigit() and time_val[3:].isdigit()):
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    hh = int(time_val[:2])
    mm = int(time_val[3:])
    if hh > 23 or mm > 59:
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    # Thêm vào cuối danh sách chờ (giữ thứ tự đăng ký)
    waitlist.append((code, name, tier, points, time_val))
    return code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple: (TIER_RANK[tier], -points, time, code).
    Hạng thẻ so bằng số thứ tự qua TIER_RANK (không so chuỗi).
    Điểm dùng dấu âm để giảm dần mà không cần reverse=True.
    Không sửa waitlist gốc.
    """
    return sorted(waitlist, key=lambda r: (TIER_RANK[r[2]], -r[3], r[4], r[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp.

    Người còn lại giữ thứ tự đăng ký. Nếu waitlist trống -> ValueError.
    """
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")

    # Kiểm tra số ghế: phải là số nguyên từ 1 đến len(waitlist)
    try:
        k = int(seats_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(f"Số ghế phải từ 1 đến {len(waitlist)}")
    if k < 1 or k > len(waitlist):
        raise ValueError(f"Số ghế phải từ 1 đến {len(waitlist)}")

    # Lấy danh sách ưu tiên, lấy k người đầu
    prio = priority_list(waitlist)
    upgraded = prio[:k]
    upgraded_codes = set(p[0] for p in upgraded)

    # Xóa những người đã được cấp khỏi waitlist, giữ nguyên thứ tự đăng ký của người còn lại
    remaining = [p for p in waitlist if p[0] not in upgraded_codes]
    waitlist[:] = remaining

    return upgraded
