"""
tien_sac.py - Tính tiền sạc theo bậc bằng đệ quy (FR-08)
"""

BANG_GIA = [
    (10, 3500),   # 10 kWh đầu: 3.500đ/kWh
    (20, 4000),   # 20 kWh tiếp: 4.000đ/kWh
    (None, 4500), # Còn lại: 4.500đ/kWh
]


def dinh_dang_tien(so_tien):
    """Định dạng số tiền với cách biệt nghìn bằng dấu chấm, ví dụ 137.500."""
    return f"{so_tien:,}".replace(",", ".")


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tiền sạc bằng đệ quy (không vòng lặp / comprehension / sum / map / reduce).

    bang_gia có dạng [(số kWh của bậc, đơn giá), ..., (None, đơn giá)].
    """
    if kwh <= 0:
        return 0
    if not bang_gia:
        return 0
    khoi_luong, don_gia = bang_gia[0]
    if khoi_luong is None:
        return kwh * don_gia
    if kwh <= khoi_luong:
        return kwh * don_gia
    return khoi_luong * don_gia + tien_sac(kwh - khoi_luong, bang_gia[1:])
