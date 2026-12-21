"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def show_sub_menu():
    """In menu phụ tra cứu theo khách."""
    print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")


def _check_phone(phone_text):
    """Kiểm tra số điện thoại; trả về số đã chuẩn hóa hoặc None nếu không hợp lệ."""
    phone = phone_text.replace(" ", "")
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        return None
    return phone


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            # --- Tạo đơn ---
            phone_text = input("Số điện thoại: ").strip()
            phone = _check_phone(phone_text)
            if phone is None:
                print("Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
                continue
            items_text = input("Thuốc: ").strip()
            try:
                order_id = add_order(book, phone, items_text)
            except ValueError as error:
                print("Lỗi:", error)
                continue
            print(f"Đã tạo đơn {order_id}.")

        elif choice == "2":
            # --- Tra cứu theo khách ---
            phone_text = input("Số điện thoại: ").strip()
            phone = _check_phone(phone_text)
            if phone is None:
                print("Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
                continue
            has_orders = phone in book["by_phone"] and book["by_phone"][phone]
            if not has_orders:
                print(f"Lỗi: Khách {phone} chưa có đơn")
            show_sub_menu()
            sub_choice = input("Chọn: ").strip()
            if sub_choice == "1":
                if not has_orders:
                    print(f"Lỗi: Khách {phone} chưa có đơn")
                else:
                    ids = orders_of(book, phone)
                    print("Các đơn:", ", ".join(ids))
            elif sub_choice == "2":
                if not has_orders:
                    print(f"Lỗi: Khách {phone} chưa có đơn")
                else:
                    code, qty = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {code} ({qty})")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "3":
            # --- Hủy đơn ---
            order_text = input("Mã đơn: ").strip()
            try:
                phone = cancel_order(book, order_text)
            except ValueError as error:
                print("Lỗi:", error)
                continue
            print(f"Đã hủy đơn của khách {phone}.")

        elif choice == "4":
            # --- Thoát ---
            count = len(book["orders"])
            print(f"Đang lưu {count} đơn. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
