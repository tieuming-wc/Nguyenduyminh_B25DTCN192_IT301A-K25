"""Nghiệp vụ tính số cách xếp pallet lên dãy kệ của kho Vinamilk Bình Dương.

Một dãy kệ dài n mét (n >= 1) được lấp kín bằng pallet loại 1 mét và loại 2 mét, xếp nối nhau theo thứ tự.
Số cách xếp: ways(1) = 1, ways(2) = 2, ways(n) = ways(n - 1) + ways(n - 2)
(pallet đầu tiên dài 1 mét hoặc 2 mét, phần còn lại xếp tiếp).
"""
import timeit
from functools import lru_cache

CACHED_SAFE = 400


def ways_naive(n):
    """Số cách xếp, đệ quy trực tiếp theo công thức (không nhớ kết quả). Không vòng lặp."""
    # Trường hợp cơ sở
    if n == 1:
        return 1
    if n == 2:
        return 2
    # Bước đệ quy: pallet đầu 1 mét (còn n-1) hoặc 2 mét (còn n-2)
    return ways_naive(n - 1) + ways_naive(n - 2)


def count_calls(n):
    """Số lần ways_naive được gọi (kể cả lời gọi đầu tiên) khi tính ways_naive(n). Đệ quy, không vòng lặp,
    không chạy ways_naive."""
    # Trường hợp cơ sở: n=1 và n=2 mỗi được gọi 1 lần
    if n == 1:
        return 1
    if n == 2:
        return 1
    # Bước đệ quy: gọi hiện tại (1) + nhánh n-1 + nhánh n-2
    return 1 + count_calls(n - 1) + count_calls(n - 2)


@lru_cache(maxsize=None)
def ways_cached(n):
    """Số cách xếp, đệ quy có lru_cache: mỗi n chỉ tính một lần."""
    # Trường hợp cơ sở
    if n == 1:
        return 1
    if n == 2:
        return 2
    # Bước đệ quy: pallet đầu 1 mét hoặc 2 mét
    return ways_cached(n - 1) + ways_cached(n - 2)


def ways_loop(n):
    """Số cách xếp, viết bằng vòng lặp (dùng cho dãy kệ dài)."""
    if n == 1:
        return 1
    if n == 2:
        return 2
    # Duyệt từ 3 đến n, giữ hai giá trị trước
    prev2 = 1  # ways(1)
    prev1 = 2  # ways(2)
    for _ in range(3, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current
    return prev1


def ways(n):
    """Dùng ways_cached khi n <= CACHED_SAFE, ngược lại dùng ways_loop. Trả về bộ (số cách, "lru_cache" hoặc "vòng lặp")."""
    if n <= CACHED_SAFE:
        return ways_cached(n), "lru_cache"
    return ways_loop(n), "vòng lặp"


def layouts(n):
    """List mọi cách xếp dạng chuỗi, ví dụ n = 3: ["1+1+1", "1+2", "2+1"] (cách bắt đầu bằng 1 trước). Đệ quy."""
    # Trường hợp cơ sở
    if n == 1:
        return ["1"]
    if n == 2:
        return ["1+1", "2"]
    # Bước đệ quy: cách bắt đầu bằng 1 (còn n-1) trước, rồi cách bắt đầu bằng 2 (còn n-2)
    result = []
    for layout in layouts(n - 1):
        result.append("1+" + layout)
    for layout in layouts(n - 2):
        result.append("2+" + layout)
    return result


def parse_length(text, high):
    """Có sẵn. Chiều dài là số nguyên từ 1 đến high; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or not 1 <= int(text) <= high:
        raise ValueError(f"Chiều dài phải là số nguyên từ 1 đến {high} mét")
    return int(text)


def benchmark(sizes, number=1):
    """Với từng n trong sizes: đo bằng timeit một lần ways_naive(n) và một lần ways_cached(n) (xóa cache trước mỗi lần đo).
    Trả về list bộ (n, ms không nhớ, ms lru_cache)."""
    results = []
    for n in sizes:
        # Đo ways_naive (xóa cache trước để không bị ảnh hưởng)
        ways_cached.cache_clear()
        seconds_naive = timeit.timeit(lambda: ways_naive(n), number=number)
        ms_naive = seconds_naive * 1000 / number

        # Đo ways_cached (xóa cache trước mỗi lần đo)
        ways_cached.cache_clear()
        seconds_cached = timeit.timeit(lambda: ways_cached(n), number=number)
        ms_cached = seconds_cached * 1000 / number

        results.append((n, ms_naive, ms_cached))
    return results
