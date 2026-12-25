"""Chương trình menu dòng lệnh danh sách chờ nâng hạng Vietnam Airlines. Chạy: python main.py"""
from nang_hang import make_waitlist, add_passenger, priority_list, upgrade


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETNAM AIRLINES - CHỜ NÂNG HẠNG VN220 =====")
    print("1. Xem danh sách ưu tiên")
    print("2. Thêm hành khách chờ")
    print("3. Cấp ghế Thương gia")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. VN1003 Chi | Bạch kim | 150000 điểm | 07:20"."""
    for k, (code, name, tier, points, time) in enumerate(rows, 1):
        print("%d. %s %s | %s | %d điểm | %s" % (k, code, name, tier, points, time))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    waitlist = make_waitlist()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            # Chức năng 1: Xem danh sách ưu tiên
            prio = priority_list(waitlist)
            show_rows(prio)

        elif choice == "2":
            # Chức năng 2: Thêm hành khách chờ
            code = input("Mã hành khách: ")
            name = input("Tên: ")
            tier_text = input("Hạng thẻ: ")
            points_text = input("Điểm tích lũy: ")
            time_text = input("Giờ check-in (HH:MM): ")
            try:
                code_result = add_passenger(waitlist, code, name, tier_text, points_text, time_text)
                print(f"Đã thêm {code_result}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chức năng 3: Cấp ghế Thương gia
            seats_text = input("Số ghế: ")
            try:
                upgraded = upgrade(waitlist, seats_text)
                print("Được nâng hạng:")
                show_rows(upgraded)
                print(f"Còn {len(waitlist)} hành khách chờ")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Chức năng 4: Thoát
            print("Tạm biệt!")
            break

        else:
            # Lựa chọn không hợp lệ
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
