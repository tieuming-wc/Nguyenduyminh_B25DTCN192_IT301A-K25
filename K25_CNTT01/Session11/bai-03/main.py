"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            # Xem các mẫu in
            for i, t in enumerate(templates, 1):
                print(f"{i}. {t}")

        elif choice == "2":
            # Thêm mẫu in
            text = input("Mẫu in: ")
            try:
                add_template(templates, text)
                print(f"Đã thêm mẫu {len(templates)}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            # Kiểm tra một mẫu (menu phụ)
            print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
            sub = input("Chọn cách kiểm tra: ")
            if sub == "1":
                text = input("Mẫu in: ")
                if check_template(text) is None:
                    print("Hợp lệ")
                else:
                    print("Không hợp lệ")
            elif sub == "2":
                text = input("Mẫu in: ")
                error = check_template(text)
                if error is None:
                    print("Hợp lệ")
                else:
                    print(error)
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
