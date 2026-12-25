"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối bưu cục thứ office_text (đếm từ 1); trả (mã, tên bưu cục).

    Kiểm tra theo thứ tự: số bưu cục, mã (VP và 4 chữ số, không trùng ở mọi bưu cục), giờ, giờ không sớm hơn bưu phẩm cuối.
    """
    # Bẫy 4: kiểm tra số bưu cục trước hết (kể cả khi mã và giờ cũng sai)
    try:
        k = int(office_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(f"Bưu cục phải từ 1 đến {len(offices)}")
    if k < 1 or k > len(offices):
        raise ValueError(f"Bưu cục phải từ 1 đến {len(offices)}")

    # Chuẩn hóa mã: viết hoa, bỏ khoảng trắng
    code = code.strip().upper()
    # Kiểm tra mã có dạng VP và 4 chữ số
    if len(code) != 6 or code[:2] != "VP" or not code[2:].isdigit():
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    # Kiểm tra mã đã tồn tại ở bất kỳ bưu cục nào (không trùng mã)
    for _, parcels in offices:
        for _, existing_code in parcels:
            if existing_code == code:
                raise ValueError(f"Mã bưu phẩm đã có: {code}")

    # Kiểm tra định dạng giờ
    t = check_time(time_text)

    # Kiểm tra giờ không sớm hơn bưu phẩm cuối của bưu cục đó
    office_name, parcels = offices[k - 1]
    if parcels and t < parcels[-1][0]:
        raise ValueError(f"Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục ({parcels[-1][0]})")

    # Thêm bưu phẩm vào cuối danh sách của bưu cục
    parcels.append((t, code))
    return (code, office_name)


def merge_two(left, right):
    """Trộn hai list đã xếp theo giờ thành list MỚI; cùng giờ lấy left trước; trả (list, số phép so sánh).

    Dùng toán tử <= để khi hai bưu phẩm cùng giờ, phần tử của list trái (bưu cục đứng trước)
    được lấy trước, đảm bảo tính ổn định theo thứ tự bưu cục.
    """
    result = []
    i = j = 0
    comparisons = 0
    # Trộn hai phần còn lại của hai list
    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Phần còn lại của list nào chưa hết thì đính vào sau
    result.extend(left[i:])
    result.extend(right[j:])
    return (result, comparisons)


def merge_all(offices):
    """Bảng kê chung: trộn lần lượt từng bưu cục vào kết quả (bắt đầu từ list rỗng); trả (list MỚI, tổng số phép so sánh).

    Cùng giờ thì bưu phẩm của bưu cục đứng trước trong danh sách đi trước.
    Không sửa dữ liệu bưu cục (merge_two tạo list mới, không splice vào list gốc).
    """
    result = []
    total_comparisons = 0
    for _, parcels in offices:
        result, comp = merge_two(result, parcels)
        total_comparisons += comp
    return (result, total_comparisons)


def in_window(offices, start_text, end_text):
    """Các bưu phẩm của bảng kê chung có giờ nhận từ start đến end (tính cả hai đầu)."""
    # Kiểm tra định dạng giờ bắt đầu và kết thúc
    start = check_time(start_text)
    end = check_time(end_text)
    # Kiểm tra giờ bắt đầu không muộn hơn giờ kết thúc
    if start > end:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")
    # Lấy bảng kê chung rồi lọc theo khung giờ (tính cả hai đầu)
    merged, _ = merge_all(offices)
    return [(t, c) for t, c in merged if start <= t <= end]
