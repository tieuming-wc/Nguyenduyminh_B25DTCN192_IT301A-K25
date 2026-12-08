"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000"). Hàm không gọi input() hay print()."""
    text = text.strip()
    try:
        price = int(text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000") from None
    if price < 1000 or price > 10_000_000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả;
    rỗng trả ([], None). Hàm không sửa danh sách prices."""
    if not prices:
        return ([], None)
    k_eff = min(k, len(prices))
    recent = prices[-k_eff:]
    avg = sum(recent) // k_eff
    return (recent, avg)


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1). Hàm không gọi input() hay print()."""
    if len(prices) < 2:
        return None
    min_price = prices[0]
    min_version = 1
    best_profit = 0
    best_buy = None
    best_sell = None
    for i in range(1, len(prices)):
        price = prices[i]
        version = i + 1
        if price < min_price:
            min_price = price
            min_version = version
        else:
            profit = price - min_price
            if profit > best_profit:
                best_profit = profit
                best_buy = min_version
                best_sell = version
    if best_profit <= 0:
        return None
    return (best_buy, best_sell, best_profit)


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof
    của list giá. Trả về list bộ (n, ms, byte)."""
    results = []
    for n in sizes:
        prices = make_big_prices(n)
        timer = timeit.Timer(lambda: best_trade(prices))
        seconds = timer.timeit(number=number)
        ms = seconds * 1000 / number  # thời gian trung bình mỗi lần chạy, đơn vị ms
        byte_size = sys.getsizeof(prices)  # chỉ kích thước list (mảng con trỏ), KHÔNG tính bộ nhớ các đối số int bên trong
        results.append((n, ms, byte_size))
    return results