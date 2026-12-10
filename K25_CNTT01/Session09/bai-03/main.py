"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page, check_code


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            # Xem danh sách (menu phụ)
            print("1. Toàn bộ  2. Một trang 3 khách")
            sub = input("Chọn cách xem: ").strip()
            if sub == "1":
                print(customers.to_text())
                print("Tổng: %d khách" % customers.count())
            elif sub == "2":
                start = input("Từ vị trí: ").strip()
                try:
                    page_items = page(customers, start)
                    for pos, code in page_items:
                        print("%d. %s" % (pos, code))
                except ValueError as error:
                    print("Lỗi: %s" % error)
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "2":
            # Khách đặt cọc (thêm cuối)
            code_text = input("Mã khách: ").strip()
            try:
                code, pos = deposit(customers, code_text)
                print("Đã nhận cọc của %s, vị trí %d." % (code, pos))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            # Chèn khách ưu tiên (kiểm tra mã trước, vị trí sau)
            code_text = input("Mã khách: ").strip()
            try:
                check_code(customers, code_text)
            except ValueError as error:
                print("Lỗi: %s" % error)
                continue
            position_text = input("Vị trí: ").strip()
            try:
                code, pos = prioritize(customers, code_text, position_text)
                print("Đã chèn %s vào vị trí %d." % (code, pos))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            # Hủy suất theo vị trí
            position_text = input("Vị trí: ").strip()
            try:
                code, pos = cancel_at(customers, position_text)
                print("Đã hủy suất của %s (vị trí %d)." % (code, pos))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
