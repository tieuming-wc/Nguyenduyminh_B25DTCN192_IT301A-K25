"""Nghiệp vụ tính tiền điện bậc thang cho một tổ dân phố, Điện lực EVN Hà Nội.

Mỗi hộ là một list: [mã khách hàng, tên chủ hộ, chỉ số cũ, chỉ số mới] (kWh). Điện tiêu thụ = chỉ số mới - chỉ số cũ.
Bảng giá bậc thang (minh họa, chưa gồm VAT) là list các bộ (số kWh của bậc, đơn giá đồng/kWh); bậc cuối có số kWh None (không giới hạn).
Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

TIERS = [(50, 1893), (50, 1956), (100, 2271), (100, 2860), (100, 3197), (None, 3302)]
SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tiền điện (đồng) của kwh kWh theo bảng tiers. Đệ quy trên các bậc, không vòng lặp."""
    # Trường hợp cơ sở: không còn điện hoặc hết bảng giá -> tiền 0
    if kwh <= 0 or not tiers:
        return 0
    limit, rate = tiers[0]
    # Bậc cuối (limit is None) tính tất cả số kWh còn lại
    if limit is None:
        use = kwh
    else:
        use = min(kwh, limit)
    # Tiền bậc hiện tại + tiền của phần kWh còn lại với các bậc tiếp theo
    return use * rate + bill(kwh - use, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """List bộ (bậc, số kWh, tiền) cho các bậc có dùng điện, bậc 1 trước. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: không còn điện hoặc hết bảng giá -> danh sách rỗng
    if kwh <= 0 or not tiers:
        return []
    limit, rate = tiers[0]
    if limit is None:
        use = kwh
    else:
        use = min(kwh, limit)
    result = []
    if use > 0:
        result.append((level, use, use * rate))
    # Ghép bậc hiện tại với chi tiết các bậc còn lại
    return result + breakdown(kwh - use, tiers[1:], level + 1)


def total_bill(customers, tiers):
    """Tổng tiền điện của mọi hộ. Đệ quy trên list hộ, không vòng lặp."""
    # Trường hợp cơ sở: danh sách rỗng -> tổng 0
    if not customers:
        return 0
    # Tiền của hộ đầu tiên + tổng tiền của các hộ còn lại
    return bill(usage(customers[0]), tiers) + total_bill(customers[1:], tiers)


def top_user(customers):
    """Hộ dùng nhiều kWh nhất; bằng nhau lấy hộ đứng trước; rỗng trả None. Đệ quy, không vòng lặp, không max()."""
    # Trường hợp cơ sở: danh sách rỗng -> None
    if not customers:
        return None
    # Trường hợp cơ sở: chỉ còn 1 hộ -> trả về hộ đó
    if len(customers) == 1:
        return customers[0]
    # Tìm hộ dùng nhiều nhất trong phần còn lại
    rest_top = top_user(customers[1:])
    # Nếu hộ đầu tiên dùng >= hous dùng nhiều nhất phần còn lại, lấy hộ đầu
    # (bằng nhau lấy hộ đứng trước)
    if usage(customers[0]) >= usage(rest_top):
        return customers[0]
    return rest_top


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho hộ có mã code, trả về hộ đó. Lỗi (dữ liệu giữ nguyên): "Không có khách hàng <MÃ>",
    "Chỉ số phải là số nguyên không âm", "Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)"."""
    code_clean = code.strip().upper()
    # Tìm hộ theo mã (không phân hoa thường)
    for customer in customers:
        if customer[0] == code_clean:
            # Mã hợp lệ, xác thực chỉ số mới
            try:
                reading = int(reading_text)
            except (ValueError, TypeError):
                raise ValueError("Chỉ số phải là số nguyên không âm")
            if reading < 0:
                raise ValueError("Chỉ số phải là số nguyên không âm")
            old_reading = customer[2]
            if reading < old_reading:
                raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({old_reading})")
            # Cập nhật chỉ số mới và trả về hộ
            customer[3] = reading
            return customer
    # Không tìm thấy mã khách hàng
    raise ValueError(f"Không có khách hàng {code_clean}")
