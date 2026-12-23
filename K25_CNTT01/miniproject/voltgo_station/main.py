# main.py - FR-10 (Nhóm B, AI-1)
# Giao diện menu dòng lệnh.
# C-05: hàm nghiệp vụ KHÔNG gọi input()/print(); main chỉ gọi hàm của các module,
# không lặp logic nghiệp vụ.

import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")
except Exception:
    pass

from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


def _input(prompt):
    """Đọc an toàn, tránh dừng chương trình khi EOF (Ctrl+Z / Ctrl+D)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def _hien_thi_danh_sach(ds):
    return ", ".join(ds) if ds else "trống"


def _hien_thi_lich_sac(lich_sac):
    return _hien_thi_danh_sach(lich_sac.ds_lich)


def _xu_ly_xe_den(tram):
    bien_so_text = _input("Biển số: ")
    if bien_so_text is None:
        print("Lỗi: Dữ liệu nhập không hợp lệ.")
        return
    pin_text = _input("Phần trăm pin: ")
    if pin_text is None:
        print("Lỗi: Dữ liệu nhập không hợp lệ.")
        return
    try:
        loai, bien_so = tram.xe_den(bien_so_text, pin_text)
    except ValueError as e:
        print(f"Lỗi: {e}")
        return
    if loai == "uu_tien":
        print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
    else:
        print(f"Đã xếp {bien_so} vào hàng thường.")


def _xu_ly_goi_xe(tram):
    bien_so = tram.goi_xe()
    if bien_so is None:
        print("Không có xe đang chờ.")
    else:
        print(f"Mời xe {bien_so} vào trụ sạc.")


def _xu_ly_roi_hang(tram):
    bien_so_text = _input("Biển số: ")
    if bien_so_text is None:
        print("Lỗi: Dữ liệu nhập không hợp lệ.")
        return
    try:
        bien_so = chuan_hoa_bien_so(bien_so_text)
    except ValueError as e:
        print(f"Lỗi: {e}")
        return
    if tram.roi_hang(bien_so):
        print(f"Xe {bien_so} đã rời hàng chờ.")
    else:
        print("Lỗi: Không tìm thấy xe trong hàng chờ")


def _xu_ly_xem_hang(tram):
    uu = tram.hang_uu_tien.to_list()
    th = tram.hang_thuong.to_list()
    gan = list(tram.gan_day)
    print(f"Ưu tiên ({len(uu)}): {_hien_thi_danh_sach(uu)}")
    print(f"Thường ({len(th)}): {_hien_thi_danh_sach(th)}")
    print(f"Vừa gọi: {_hien_thi_danh_sach(gan)}")


def _xu_ly_dat_lich(tram, lich_sac):
    bien_so_text = _input("Biển số: ")
    if bien_so_text is None:
        print("Lỗi: Dữ liệu nhập không hợp lệ.")
        return
    try:
        bien_so = chuan_hoa_bien_so(bien_so_text)
    except ValueError as e:
        print(f"Lỗi: {e}")
        return
    try:
        lich_sac.dat_lich(bien_so)
    except ValueError as e:
        print(f"Lỗi: {e}")
        return
    print(f"Đã đặt lịch cho {bien_so}.")
    print(f"Lịch sạc: {_hien_thi_lich_sac(lich_sac)}")


def _xu_ly_huy_lich(tram, lich_sac):
    bien_so_text = _input("Biển số: ")
    if bien_so_text is None:
        print("Lỗi: Dữ liệu nhập không hợp lệ.")
        return
    try:
        bien_so = chuan_hoa_bien_so(bien_so_text)
    except ValueError as e:
        print(f"Lỗi: {e}")
        return
    if lich_sac.huy_lich(bien_so):
        print(f"Đã huỷ lịch của {bien_so}.")
    else:
        print("Lỗi: Không có lịch của xe này")
    print(f"Lịch sạc: {_hien_thi_lich_sac(lich_sac)}")


def _xu_ly_hoan_tac(tram, lich_sac):
    bien_so = lich_sac.hoan_tac()
    if bien_so is None:
        print("Không có thao tác để hoàn tác.")
    else:
        print(f"Đã hoàn tác thao tác của {bien_so}.")
    print(f"Lịch sạc: {_hien_thi_lich_sac(lich_sac)}")


def _xu_ly_lam_lai(tram, lich_sac):
    bien_so = lich_sac.lam_lai()
    if bien_so is None:
        print("Không có thao tác để làm lại.")
    else:
        print(f"Đã làm lại thao tác của {bien_so}.")
    print(f"Lịch sạc: {_hien_thi_lich_sac(lich_sac)}")


def _xu_ly_tien_sac(tram):
    kwh_text = _input("Số kWh: ")
    if kwh_text is None:
        print("Lỗi: Dữ liệu nhập không hợp lệ.")
        return
    try:
        kwh = int(kwh_text)
    except ValueError:
        print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
        return
    if kwh < 1 or kwh > 200:
        print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
        return
    tien = tien_sac(kwh)
    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}đ")


def _xu_ly_do_hieu_nang(tram):
    ket_qua = do_goi_het([20000, 40000, 80000])
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n, ms_list, ms_linked, ms_deque in ket_qua:
        print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")


def main():
    tram = TramSac()
    lich_sac = LichSac()

    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm")
    print("2. Gọi xe vào trụ sạc")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Huỷ lịch sạc")
    print("7. Hoàn tác lịch")
    print("8. Làm lại lịch")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")

    while True:
        try:
            lua_chon = _input("Chọn chức năng (0-10): ")
        except EOFError:
            print("Tạm biệt!")
            break
        if lua_chon is None:
            print("Tạm biệt!")
            break

        if lua_chon == "1":
            _xu_ly_xe_den(tram)
        elif lua_chon == "2":
            _xu_ly_goi_xe(tram)
        elif lua_chon == "3":
            _xu_ly_roi_hang(tram)
        elif lua_chon == "4":
            _xu_ly_xem_hang(tram)
        elif lua_chon == "5":
            _xu_ly_dat_lich(tram, lich_sac)
        elif lua_chon == "6":
            _xu_ly_huy_lich(tram, lich_sac)
        elif lua_chon == "7":
            _xu_ly_hoan_tac(tram, lich_sac)
        elif lua_chon == "8":
            _xu_ly_lam_lai(tram, lich_sac)
        elif lua_chon == "9":
            _xu_ly_tien_sac(tram)
        elif lua_chon == "10":
            _xu_ly_do_hieu_nang(tram)
        elif lua_chon == "0":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        print()


if __name__ == "__main__":
    main()
