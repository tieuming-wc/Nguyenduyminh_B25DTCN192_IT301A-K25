"""
main.py - Giao diện menu dòng lệnh (FR-10)
Chỉ gọi hàm của các module, không lặp logic nghiệp vụ.
"""

from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


def hien_thi_menu():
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


def format_danh_sach(ds):
    if not ds:
        return "trống"
    return ", ".join(ds)


def lay_lich_sac_text(lich_sac):
    return format_danh_sach(lich_sac.ds_lich.to_list())


def chuc_nang_1(tram):
    bien_so_text = input("Biển số: ")
    pin_text = input("Phần trăm pin: ")
    loai, bien_so = tram.xe_den(bien_so_text, pin_text)
    if loai == "uu_tien":
        print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
    else:
        print(f"Đã xếp {bien_so} vào hàng thường.")


def chuc_nang_2(tram):
    bien_so = tram.goi_xe()
    if bien_so is None:
        print("Không có xe đang chờ.")
    else:
        print(f"Mời xe {bien_so} vào trụ sạc.")


def chuc_nang_3(tram):
    bien_so_text = input("Biển số: ")
    if tram.roi_hang(bien_so_text):
        print(f"Xe {bien_so_text} đã rời hàng chờ.")
    else:
        print("Lỗi: Không tìm thấy xe trong hàng chờ")


def chuc_nang_4(tram):
    uu = tram.hang_uu_tien.to_list()
    thuong = tram.hang_thuong.to_list()
    gan_day = list(tram.gan_day)
    print(f"Ưu tiên ({len(uu)}): {format_danh_sach(uu)}")
    print(f"Thường ({len(thuong)}): {format_danh_sach(thuong)}")
    print(f"Vừa gọi: {format_danh_sach(gan_day)}")


def chuc_nang_5(lich_sac):
    bien_so_text = input("Biển số: ")
    try:
        lich_sac.dat_lich(bien_so_text)
    except ValueError as e:
        print(f"Lỗi: {e}")
        if str(e) not in ("Biển số không hợp lệ", "Xe đã có lịch sạc"):
            print(f"Lịch sạc: {lay_lich_sac_text(lich_sac)}")
        return
    print(f"Đã đặt lịch cho {bien_so_text}.")
    print(f"Lịch sạc: {lay_lich_sac_text(lich_sac)}")


def chuc_nang_6(lich_sac):
    bien_so_text = input("Biển số: ")
    try:
        ket_qua = lich_sac.huy_lich(bien_so_text)
    except ValueError as e:
        print(f"Lỗi: {e}")
        if str(e) != "Biển số không hợp lệ":
            print(f"Lịch sạc: {lay_lich_sac_text(lich_sac)}")
        return
    if ket_qua:
        print(f"Đã huỷ lịch của {bien_so_text}.")
    else:
        print("Lỗi: Không có lịch của xe này")
    print(f"Lịch sạc: {lay_lich_sac_text(lich_sac)}")


def chuc_nang_7(lich_sac):
    bien_so = lich_sac.hoan_tac()
    if bien_so is None:
        print("Không có thao tác để hoàn tác.")
    else:
        print(f"Đã hoàn tác thao tác của {bien_so}.")
    print(f"Lịch sạc: {lay_lich_sac_text(lich_sac)}")


def chuc_nang_8(lich_sac):
    bien_so = lich_sac.lam_lai()
    if bien_so is None:
        print("Không có thao tác để làm lại.")
    else:
        print(f"Đã làm lại thao tác của {bien_so}.")
    print(f"Lịch sạc: {lay_lich_sac_text(lich_sac)}")


def chuc_nang_9():
    kwh_text = input("Số kWh: ")
    try:
        kwh = int(kwh_text)
    except (ValueError, TypeError):
        print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
        return
    if kwh < 1 or kwh > 200:
        print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
        return
    tien = tien_sac(kwh)
    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}đ")


def chuc_nang_10():
    ket_qua = do_goi_het([20000, 40000, 80000])
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n, ms_list, ms_linked, ms_deque in ket_qua:
        print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")


def main():
    tram = TramSac()
    lich_sac = LichSac()
    hien_thi_menu()
    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()
        if lua_chon == "0":
            print("Tạm biệt!")
            break
        try:
            if lua_chon == "1":
                chuc_nang_1(tram)
            elif lua_chon == "2":
                chuc_nang_2(tram)
            elif lua_chon == "3":
                chuc_nang_3(tram)
            elif lua_chon == "4":
                chuc_nang_4(tram)
            elif lua_chon == "5":
                chuc_nang_5(lich_sac)
            elif lua_chon == "6":
                chuc_nang_6(lich_sac)
            elif lua_chon == "7":
                chuc_nang_7(lich_sac)
            elif lua_chon == "8":
                chuc_nang_8(lich_sac)
            elif lua_chon == "9":
                chuc_nang_9()
            elif lua_chon == "10":
                chuc_nang_10()
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as e:
            print(f"Lỗi: {e}")
        print()


if __name__ == "__main__":
    main()
