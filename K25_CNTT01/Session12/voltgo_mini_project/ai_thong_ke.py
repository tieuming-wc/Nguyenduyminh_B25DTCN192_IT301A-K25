"""
ai_thong_ke.py - Báo cáo cuối ngày do AI viết (FR-11, AI-2)

Ba hàm ai_* dưới đây là mã do AI viết sẵn và cần được đánh giá
(giữ / sửa / loại bỏ). Hàm bo_phien_xong được viết để đòi hỏi FR-11.
"""


def ai_tong_tien(ds_phien):
    """AI viết: tính tổng tiền các phiên.

    Vấn đề: giả định mọi phiên đều có khóa "tien"; thiếu khóa gây KeyError.
    Xét xử lý: SỬA (bổ sung kiểm tra khóa / giá trị mặc định).
    """
    tong = 0
    for p in ds_phien:
        tong += p["tien"]
    return tong


def ai_dem_xong(ds_phien):
    """AI viết: đếm số phiên có trạng thái "xong".

    Vấn đề: điều kiện ngược (đếm các phiên KHÔNG phải "xong").
    Xét xử lý: SỬA (đổi != thành ==).
    """
    dem = 0
    for p in ds_phien:
        if p.get("trang_thai") != "xong":
            dem += 1
    return dem


def ai_phan_loai(ds_phien):
    """AI viết: phân loại phiên theo mức pin.

    Vấn đề: dùng dict làm công cụ tra cứu (phạm ràng buộc C-03) và gán nhầm nhóm pin.
    Xét xử lý: LOẠI BỎ / VVIẾT LẠI mà không dùng dict.
    """
    ket_qua = {}
    for p in ds_phien:
        pin = p.get("pin", 0)
        nhom = "uu_tien" if pin >= 20 else "thuong"
        ket_qua[nhom] = ket_qua.get(nhom, 0) + 1
    return ket_qua


def bo_phien_xong(ds_phien):
    """Trả list MỚI chứa các phiên có trang_thai khác "xong".

    Giữ thứ tự, không sửa đầu vào, chạy O(n), không dùng dict/set.
    """
    ket_qua = []
    for p in ds_phien:
        if p.get("trang_thai") != "xong":
            ket_qua.append(p)
    return ket_qua
