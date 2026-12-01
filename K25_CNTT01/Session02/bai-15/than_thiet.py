"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Duyệt từng đơn, đếm số đơn của khách đó, thêm vào kết quả nếu đủ điều kiện.
    # Độ phức tạp: O(n), bộ nhớ phụ O(1).
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if not buyers:
        return []
    sorted_buyers = sorted(b.strip().upper() for b in buyers)
    result = []
    current = sorted_buyers[0]
    count = 1
    for i in range(1, len(sorted_buyers)):
        if sorted_buyers[i] == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = sorted_buyers[i]
            count = 1
    if count >= min_orders:
        result.append(current)
    return result


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    test_cases = [
        (["KH01", "KH01"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2),
        ([" kh02 ", "KH02", "kh02"], 2),
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
        ([], 2),
    ]
    for idx, (buyers, min_orders) in enumerate(test_cases, 1):
        print(f"Bộ {idx}:", loyal_customers(buyers, min_orders), "| fast:", loyal_customers_fast(buyers, min_orders))
