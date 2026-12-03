"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0."""
    # Ý tưởng: đệ quy thuần C(n, k) = C(n-1, k-1) + C(n-1, k). Thời gian O(2^n), bộ nhớ phụ O(n).
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


@lru_cache(maxsize=None)
def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai."""
    # Ý tưởng: đệ quy có nhớ (memoization) bằng lru_cache. Thời gian O(n*k), bộ nhớ phụ O(n*k).
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v2(n - 1, k - 1) + choose_count_v2(n - 1, k)


@lru_cache(maxsize=None)

def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    # Kiểm tra bẫy dữ liệu O(1), sau đó dùng choose_count_v2 (O(n*k)).
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
