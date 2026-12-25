"""Chương trình menu dòng lệnh bảng kê bưu phẩm Viettel Post. Chạy: python main.py"""
from bang_ke import make_offices, add_parcel, merge_all, in_window


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 06:55 | VP1003"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    offices = make_offices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Chức năng 1: Xem các bưu cục (số bưu phẩm)
            for i, (name, parcels) in enumerate(offices, 1):
                print(f"{i}. {name}: {len(parcels)} bưu phẩm")

        elif choice == "2":
            # Chức năng 2: Nhận bưu phẩm vào một bưu cục
            office_text = input("Bưu cục số: ")
            code = input("Mã bưu phẩm: ")
            time_text = input("Giờ nhận (HH:MM): ")
            try:
                code_result, office_name = add_parcel(offices, office_text, code, time_text)
                print(f"Đã nhận {code_result} tại bưu cục {office_name}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chức năng 3: Xem bảng kê chung
            merged, count = merge_all(offices)
            for i, (t, c) in enumerate(merged, 1):
                print(f"{i}. {t} | {c}")
            print(f"Tổng {len(merged)} bưu phẩm, {count} phép so sánh")

        elif choice == "4":
            # Chức năng 4: Xem bưu phẩm trong khung giờ
            start_text = input("Giờ bắt đầu (HH:MM): ")
            end_text = input("Giờ kết thúc (HH:MM): ")
            try:
                results = in_window(offices, start_text, end_text)
                if not results:
                    print("Không có bưu phẩm trong khung giờ này")
                else:
                    for i, (t, c) in enumerate(results, 1):
                        print(f"{i}. {t} | {c}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            # Chức năng 5: Thoát
            print("Tạm biệt!")
            break

        else:
            # Lựa chọn không hợp lệ
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
