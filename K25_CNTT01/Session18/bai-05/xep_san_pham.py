"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code_norm = code.strip().upper()
    if len(code_norm) != 6 or not code_norm.startswith("DMX") or not code_norm[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for p in products:
        if p[0] == code_norm:
            raise ValueError(f"Mã đã có: {code_norm}")
    name_norm = name.strip()
    if not name_norm:
        raise ValueError("Tên sản phẩm không được để trống")
    price_s = price_text.strip()
    if not price_s.isdigit() or not (10 <= int(price_s) <= 100000):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    products.append([code_norm, name_norm, int(price_s)])
    return code_norm


def _comes_before(a, b):
    """Trả về True nếu sản phẩm a đứng trước b (giá tăng dần, cùng giá theo mã)."""
    return (a[2], a[0]) < (b[2], b[0])


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    rows = [p[:] for p in products]
    n = len(rows)
    comparisons = 0
    if algorithm == "selection":
        for i in range(n - 1):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if _comes_before(rows[j], rows[min_idx]):
                    min_idx = j
            if min_idx != i:
                rows[i], rows[min_idx] = rows[min_idx], rows[i]
    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                comparisons += 1
                if _comes_before(rows[j + 1], rows[j]):
                    rows[j], rows[j + 1] = rows[j + 1], rows[j]
                    swapped = True
            if not swapped:
                break
    else:
        for i in range(1, n):
            key = rows[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if _comes_before(key, rows[j]):
                    rows[j + 1] = rows[j]
                    j -= 1
                else:
                    break
            rows[j + 1] = key
    return rows, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    results = []
    for n in sizes:
        data = [[f"DMX{k:03d}", "SP", rng.randint(10, 100000)] for k in range(n)]
        t_sel = timeit.timeit(lambda: sort_products(data, "selection"), number=1) * 1000
        t_bub = timeit.timeit(lambda: sort_products(data, "bubble"), number=1) * 1000
        t_ins = timeit.timeit(lambda: sort_products(data, "insertion"), number=1) * 1000
        results.append((n, t_sel, t_bub, t_ins))
    return results
