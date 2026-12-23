# ai_thong_ke.py - FR-11 (Nhóm B, AI-2)
# Ba hàm dưới đây do AI viết, cần đánh giá (giữ / sửa / loại bỏ) kèm dữ liệu thử.
# Sau đó implement bo_phien_xong theo yêu cầu FR-11.

# Dữ liệu thử dùng cho đánh giá ba hàm ai_*
DU_LIEU_THU = [
    {"ma": "P01", "trang_thai": "xong", "tien": 100000},
    {"ma": "P02", "trang_thai": "chua xong", "tien": 50000},
    {"ma": "P03", "trang_thai": "huy", "tien": 0},
    {"ma": "P04", "trang_thai": "xong", "tien": 200000},
    {"ma": "P05", "trang_thai": "chua xong", "tien": 75000},
]

# Dữ liệu brittlé để phát hiện lỗi của hàm ai_tinh_tong_tien (thiếu khóa "tien")
DU_LIEU_SAI_KHOA = [
    {"ma": "P01", "trang_thai": "xong"},  # không có khóa "tien"
]


def ai_tinh_tong_tien(ds_phien):
    """
    Tính tổng tiền của các phiên.
    ĐÁNH GIÁ: SỬA.
    Lỗi AI viết: truy cập p["tien"] nhưng dữ liệu phiên có thể dùng khóa khác
    hoặc thiếu khóa -> KeyError. Hàm không thay đổi đầu vào nhưng dễ vỡ.
    Dữ liệu thử phát hiện sai: DU_LIEU_SAI_KHOA -> KeyError "tien".
    """
    tong = 0
    for p in ds_phien:
        tong += p["tien"]   # <-- sai/fragile: cần thống nhất khóa và xử lý thiếu khóa
    return tong


def ai_dem_phien_xong(ds_phien):
    """
    Đếm số phiên có trạng thái "xong".
    ĐÁNH GIÁ: GIỮ.
    Hàm chạy đúng, O(n), không thay đổi đầu vào.
    Dữ liệu thử: DU_LIEU_THU -> 2.
    """
    dem = 0
    for p in ds_phien:
        if p["trang_thai"] == "xong":
            dem += 1
    return dem


def ai_phien_tre_nhat(ds_phien):
    """
    Trả về phiên mới nhất trong danh sách.
    ĐÁNH GIÁ: LOẠI BỎ.
    Lỗi AI viết: luôn trả về phần tử đầu (ds_phien[0]) thay vì phần tử cuối;
    danh sách chưa nhất thiết được sắp xếp theo thời gian, nên kết quả sai.
    """
    if not ds_phien:
        return None
    return ds_phien[0]   # <-- sai: phải trả phần tử cuối (mới nhất)


def bo_phien_xong(ds_phien):
    """
    FR-11: Trả về list MỚI chứa các phiên có trang_thai khác "xong",
    giữ thứ tự, không sửa đầu vào, chạy O(n).
    """
    ket_qua = []
    for p in ds_phien:
        if p.get("trang_thai") != "xong":
            ket_qua.append(p)
    return ket_qua
