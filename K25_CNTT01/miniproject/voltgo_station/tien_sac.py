# tien_sac.py - FR-08 (Nhóm B, AI-1)
# Tính tiền sạc theo bậc bằng ĐỆ QUY (không vòng lặp, comprehension, sum, map, reduce).

BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """
    Tính tiền sạc cho kwh kWh theo bảng giá đệ quy.
    Mỗi phần tử bang_gia: (số kWh của bậc, đơn giá) hoặc
    (None, đơn giá) cho bậc cuối cùng (áp dụng cho phần còn lại).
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


def dinh_dang_tien(so_tien):
    """Định dạng số tiền với dấu phân cách nghìn là dấu chấm, ví dụ 137500 -> '137.500'."""
    return f"{so_tien:,}".replace(",", ".")
