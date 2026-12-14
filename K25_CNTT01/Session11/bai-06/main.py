"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import make_board, add_order, finish, bench_window, SCREEN_SIZE

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    board = make_board()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            for code, mon in board.orders:
                print(f"{code} | {mon}")
            print(f"Đang hiện {len(board.orders)}/{SCREEN_SIZE} đơn")

        elif choice == "2":
            mon = input("Món: ")
            try:
                don_moi, don_cu = add_order(board, mon)
                print(f"Đã thêm {don_moi[0]}: {don_moi[1]}.")
                if don_cu is not None:
                    print(f"{don_cu[0]} rời màn hình.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            ma = input("Mã: ")
            try:
                don = finish(board, ma)
                print(f"Đã xong {don[0]}: {don[1]}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            rows = bench_window(SIZES)
            print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
            for n, t_del, t_slice, t_deque in rows:
                print(f"{n} | {t_del:.1f} | {t_slice:.1f} | {t_deque:.1f}")

        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
