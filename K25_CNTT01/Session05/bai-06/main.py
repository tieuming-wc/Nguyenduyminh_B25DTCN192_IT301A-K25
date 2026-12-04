"""Chương trình menu dòng lệnh xếp pallet kho Vinamilk. Chạy: python main.py"""
from xep_pallet import ways, count_calls, layouts, parse_length, benchmark

SIZES = (20, 24, 28)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINAMILK BÌNH DƯƠNG - XẾP PALLET =====")
    print("1. Số cách xếp một dãy kệ")
    print("2. Số lời gọi của bản không nhớ")
    print("3. Liệt kê các cách xếp")
    print("4. Đo bản không nhớ và bản lru_cache")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Chức năng 1: số cách xếp một dãy kệ (1-1000 m)
            try:
                n = parse_length(input("Chiều dài dãy kệ (m): ").strip(), 1000)
                value, method = ways(n)
                if len(str(value)) > 30:
                    print(f"Dãy {n} m có số có {len(str(value))} chữ số cách xếp (tính bằng {method}).")
                else:
                    print(f"Dãy {n} m có {value} cách xếp (tính bằng {method}).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            # Chức năng 2: số lời gọi của bản không nhớ (1-30 m)
            try:
                n = parse_length(input("Nhập n (1-30): ").strip(), 30)
                calls = count_calls(n)
                print(f"Bản không nhớ gọi hàm {calls} lần với n = {n}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chức năng 3: liệt kê các cách xếp (1-8 m)
            try:
                n = parse_length(input("Nhập n (1-8): ").strip(), 8)
                layout_list = layouts(n)
                print(f"{len(layout_list)} cách: " + ", ".join(layout_list))
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Chức năng 4: đo bản không nhớ và bản lru_cache
            print("n | không nhớ (ms) | lru_cache (ms)")
            for n, ms_naive, ms_cached in benchmark(SIZES):
                print(f"{n} | {ms_naive:.3f} | {ms_cached:.3f}")

        elif choice == "5":
            print("Đã lưu phương án xếp kho. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
