"""Chương trình menu dòng lệnh báo cáo ca trụ bơm Petrolimex. Chạy: python main.py"""
from nhat_ky_bom import FUELS, make_log, liters_text, parse_liters, record, report_fast, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PETROLIMEX - BÁO CÁO CA TRỤ BƠM =====")
    print("1. Xem nhật ký bơm")
    print("2. Ghi lần bơm")
    print("3. Báo cáo ca")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    log = make_log()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            current = log.head
            if current is None:
                print("Nhật ký trống.")
            while current is not None:
                code, fuel, dl = current.value
                print(f"{code} | {fuel} | {liters_text(dl)} lít")
                current = current.next
        elif choice == "2":
            fuel_text = input("Nhiên liệu (RON95/E5/DO): ")
            liters = input("Số lít: ")
            try:
                code, fuel, dl = record(log, fuel_text, liters)
                print(f"Đã ghi {code}: {fuel} {liters_text(dl)} lít.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            threshold_text = input("Ngưỡng (lít): ")
            try:
                threshold = parse_liters(threshold_text)
                totals, largest, over = report_fast(log, threshold)
                print(f"RON95: {liters_text(totals[0])} lít | E5: {liters_text(totals[1])} lít | DO: {liters_text(totals[2])} lít")
                print(f"Lần bơm nhiều nhất: {largest if largest is not None else 'Không có'}")
                print(f"Từ {liters_text(threshold)} lít trở lên: {', '.join(over) if over else 'Không có'}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            print("n | bản cũ (ms) | bản mới (ms)")
            for n, ms_slow, ms_fast in benchmark(SIZES):
                print(f"{n} | {ms_slow:.2f} | {ms_fast:.2f}")
        elif choice == "5":
            print("Đã chốt ca. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
