"""Xếp hạng sản phẩm theo điểm đánh giá trung bình trên Lazada."""


def is_valid_counts(counts):
    """Có sẵn. Hợp lệ khi là list đúng 5 số nguyên không âm (số lượt 1 sao đến 5 sao)."""
    return isinstance(counts, list) and len(counts) == 5 and all(isinstance(c, int) and c >= 0 for c in counts)


def summary(counts):
    """Trả về (tổng số sao, số lượt đánh giá) từ 5 số đếm."""
    total_stars = 0
    total_reviews = 0
    for star, cnt in enumerate(counts, 1):
        total_stars += star * cnt
        total_reviews += cnt
    return total_stars, total_reviews


def _comes_before(a, b):
    """So sánh hai sản phẩm (code, stars, total): điểm trung bình cao hơn trước (nhân chéo, không chia),
    cùng điểm thì nhiều đánh giá hơn trước, vẫn bằng thì mã nhỏ hơn trước."""
    code_a, stars_a, total_a = a
    code_b, stars_b, total_b = b
    left = stars_a * total_b
    right = stars_b * total_a
    if left != right:
        return left > right
    if total_a != total_b:
        return total_a > total_b
    return code_a < code_b


def _insertion_sort(items, before_fn):
    """Sắp xếp tại chỗ bằng Insertion sort theo hàm so sánh before_fn."""
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0 and before_fn(key, items[j]):
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key


def rank_products(products):
    """Các dòng xếp hạng: sản phẩm có đánh giá, rồi sản phẩm chưa có đánh giá, rồi dòng bỏ qua."""
    ranked = []
    unrated = []
    invalid = []
    for code, counts in products:
        if not is_valid_counts(counts):
            invalid.append(code)
            continue
        stars, total = summary(counts)
        if total == 0:
            unrated.append(code)
        else:
            ranked.append((code, stars, total))

    _insertion_sort(ranked, _comes_before)
    _insertion_sort(unrated, lambda a, b: a < b)

    lines = []
    for idx, (code, stars, total) in enumerate(ranked, 1):
        lines.append(f"{idx}. {code} | {stars / total:.2f} sao | {total} đánh giá")
    for code in unrated:
        lines.append(f"- {code} | chưa có đánh giá")
    for code in invalid:
        lines.append(f"Bỏ qua {code}: số đánh giá không hợp lệ")
    return lines


if __name__ == "__main__":
    products = [("SP201", [0, 0, 1, 3, 9]), ("SP202", [0, 0, 0, 1, 1]), ("SP203", [0, 0, 1, 1, 4]),
                ("SP204", [0, 0, 0, 2, 2]), ("SP209", [0, 0, 0, 0, 0]), ("SP205", [0, 0, 0, 1, 2]),
                ("SP210", [1, 2, -1, 0, 3]), ("SP206", [2, 0, 0, 0, 0]), ("SP207", [0, 0, 0, 0, 0])]
    for line in rank_products(products):
        print(line)
