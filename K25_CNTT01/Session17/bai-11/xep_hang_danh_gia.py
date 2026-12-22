"""Xếp hạng sản phẩm theo điểm đánh giá trung bình trên Lazada."""


def is_valid_counts(counts):
    """Có sẵn. Hợp lệ khi là list đúng 5 số nguyên không âm (số lượt 1 sao đến 5 sao)."""
    return isinstance(counts, list) and len(counts) == 5 and all(isinstance(c, int) and c >= 0 for c in counts)


def summary(counts):
    """Trả về (tổng số sao, số lượt đánh giá) từ 5 số đếm."""
    tong_sao = 0
    so_luot = 0
    for i in range(5):
        tong_sao += (i + 1) * counts[i]
        so_luot += counts[i]
    return (tong_sao, so_luot)


def _comes_before(a, b):
    """Kiểm tra sản phẩm a đứng trước sản phẩm b trong bảng xếp hạng.

    a, b là tuple (ma, counts, tong_sao, so_luot).
    So sánh điểm trung bình s1/t1 và s2/t2 KHÔNG dùng phép chia:
        s1/t1 > s2/t2  <=>  s1 * t2 > s2 * t1      (vì t1, t2 > 0)
    Chứng minh: nhân hai vế desigualdade s1/t1 > s2/t2 bằng t1*t2 (đương số dương)
    thu được s1*t2 > s2*t1. Do đó phép nhân chéo hoàn toàn tương đương và chính xác.
    """
    ma1, _, s1, t1 = a
    ma2, _, s2, t2 = b

    # 1. Điểm trung bình cao hơn đứng trước (so sánh bằng nhân chéo, không chia)
    left = s1 * t2
    right = s2 * t1
    if left != right:
        return left > right

    # 2. Cùng điểm: nhiều lượt đánh giá hơn đứng trước
    if t1 != t2:
        return t1 > t2

    # 3. Vẫn cùng: mã nhỏ hơn đứng trước
    return ma1 < ma2


def _merge_sort(arr, cmp):
    """Sắp xếp merge sort (O(n log n), ổn định). Không dùng sort() / sorted()."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = _merge_sort(arr[:mid], cmp)
    right = _merge_sort(arr[mid:], cmp)
    return _merge(left, right, cmp)


def _merge(left, right, cmp):
    """Trộn hai danh sách đã xếp theo hàm so sánh cmp."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if cmp(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def rank_products(products):
    """Các dòng xếp hạng: sản phẩm có đánh giá, rồi sản phẩm chưa có đánh giá, rồi dòng bỏ qua."""
    # B1: Tách thành ba nhóm
    ranked = []
    no_review = []
    skipped = []

    for ma, counts in products:
        if not is_valid_counts(counts):
            skipped.append(ma)
            continue
        tong_sao, so_luot = summary(counts)
        if so_luot == 0:
            no_review.append((ma, counts))
        else:
            ranked.append((ma, counts, tong_sao, so_luot))

    # B2: Xếp nhóm có đánh giá theo quy tắc: điểm cao → nhiều lượt → mã nhỏ
    ranked = _merge_sort(ranked, _comes_before)

    # B3: Xếp nhóm chưa có đánh giá theo mã tăng dần
    def _ma_tang(a, b):
        return a[0] < b[0]
    no_review = _merge_sort(no_review, _ma_tang)

    # B4: Tạo danh sách dòng đầu ra
    lines = []
    for stt, (ma, counts, tong_sao, so_luot) in enumerate(ranked, start=1):
        avg = tong_sao / so_luot
        lines.append(f"{stt}. {ma} | {avg:.2f} sao | {so_luot} đánh giá")

    for ma, _ in no_review:
        lines.append(f"- {ma} | chưa có đánh giá")

    for ma in skipped:
        lines.append(f"Bỏ qua {ma}: số đánh giá không hợp lệ")

    return lines


if __name__ == "__main__":
    products = [("SP201", [0, 0, 1, 3, 9]), ("SP202", [0, 0, 0, 1, 1]), ("SP203", [0, 0, 1, 1, 4]),
                ("SP204", [0, 0, 0, 2, 2]), ("SP209", [0, 0, 0, 0, 0]), ("SP205", [0, 0, 0, 1, 2]),
                ("SP210", [1, 2, -1, 0, 3]), ("SP206", [2, 0, 0, 0, 0]), ("SP207", [0, 0, 0, 0, 0])]
    for line in rank_products(products):
        print(line)
