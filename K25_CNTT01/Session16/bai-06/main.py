"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def format_cart(cart):
    """Định dạng giỏ hàng thành chuỗi 'SKU xqty, SKU xqty, ...'."""
    return ", ".join(f"{sku} x{qty}" for sku, qty in cart.items())


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    cart = {"SRM0101": 2, "TONER22": 1}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            # Xem giỏ
            print(format_cart(cart))

        elif choice == "2":
            # Thêm sản phẩm
            text = input("Sản phẩm: ").strip()
            try:
                sku, new_qty = add_item(cart, text)
            except ValueError as error:
                print("Lỗi:", error)
                continue
            print(f"Giỏ có {sku} x{new_qty}.")

        elif choice == "3":
            # Bỏ sản phẩm
            sku_text = input("Mã sản phẩm: ").strip()
            try:
                qty = remove_item(cart, sku_text)
            except ValueError as error:
                print("Lỗi:", error)
                continue
            print(f"Đã bỏ {qty} sản phẩm.")

        elif choice == "4":
            # Dán nhiều dòng
            pasted = input("Dán dòng: ").strip()
            try:
                count = merge_lines(cart, pasted)
            except ValueError as error:
                print("Lỗi:", error)
                continue
            print(f"Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm.")

        elif choice == "5":
            # Đo bộ nhớ
            rows = memory_report(SIZES)
            print("n | list (byte) | set (byte) | dict (byte)")
            for n, list_size, set_size, dict_size in rows:
                print(f"{n} | {list_size} | {set_size} | {dict_size}")

        elif choice == "6":
            # Thoát
            print("Đã lưu giỏ hàng. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
