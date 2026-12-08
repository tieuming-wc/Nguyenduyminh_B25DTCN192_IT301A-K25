"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới làm kết quả), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def _normalize_code(code):
    """Chuẩn hóa mã đơn: bỏ khoảng trắng hai đầu, in hoa (ví dụ " pc1007" -> "PC1007")."""
    return code.strip().upper()


def _is_valid_code(code):
    """Kiểm tra mã đơn có dạng "PC" + đúng 4 chữ số."""
    return len(code) == 6 and code[:2] == "PC" and code[2:].isdigit()


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối danh sách, trả về đơn đã thêm.

    Kiểm tra lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương".
    Hàm không gọi input() hay print().
    """
    code = _normalize_code(code)
    if not _is_valid_code(code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    text = amount_text.strip()
    try:
        amount = int(text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương") from None
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy.

    Không có đơn nào để hủy -> ValueError("Không có đơn <MÃ> đang chờ").
    Mã đơn không phân biệt hoa thường.
    """
    code = _normalize_code(code)
    count = 0
    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1
    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")
    return count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối
    (thứ tự giữa các đơn "HUY" không quan trọng).

    Tại chỗ, một lượt duyệt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list).
    """
    write = 0
    assigns = 0
    kept = 0  # số đơn "MOI" đã dồn lên đầu
    cancelled = []  # giữ tham chiếu các đơn "HUY" gặp trong lượt duyệt, ghi về cuối sau cùng
    for read in range(len(orders)):
        order = orders[read]
        if order[1] == "MOI":
            if read != write:  # bỏ qua ghi tự vào chính vị trí đó
                orders[write] = order
                assigns += 1
            write += 1
            kept += 1
        else:
            cancelled.append(order)
    for order in cancelled:
        orders[write] = order
        assigns += 1
        write += 1
    return kept, assigns


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (đơn "MOI" lên đầu, giữ thứ tự), trả về số đơn đã bỏ.

    Tại chỗ: dồn rồi cắt phần đuôi một lần bằng `del orders[write:]`, không dịch từng phần tử.
    """
    write = 0
    removed = 0
    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if read != write:
                orders[write] = orders[read]
            write += 1
        else:
            removed += 1
    del orders[write:]  # cắt một lần duy nhất, không dịch phần tử nào
    return removed


def merge_duplicates(orders):
    """Gộp các đơn liền nhau cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau.
    Tại chỗ, một lượt. Trả về số đơn đã bỏ.
    """
    write = 0
    removed = 0
    for read in range(len(orders)):
        if write == 0 or orders[read][0] != orders[write - 1][0]:
            if read != write:
                orders[write] = orders[read]
            write += 1
        else:
            removed += 1
    del orders[write:]
    return removed


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa;
    không dùng reverse(), [::-1], reversed().
    """
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1