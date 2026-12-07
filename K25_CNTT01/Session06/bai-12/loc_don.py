"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy khỏi orders (list các bộ (mã, trạng thái)), giữ thứ tự đơn còn lại; trả về số đơn đã xóa.

    Dùng kỹ thuật hai con trỏ (read/write) duyệt mỗi đơn đúng một lần:
    - read  quét từng đơn từ đầu đến cuối.
    - write chỉ tiến mà khi gặp đơn KHÔNG hủy, sao chép đơn đó về vị trí write.
    Sau khi duyệt xong, phần thừa từ write đến cuối được cắt bằng del (không dùng .remove/.pop/.insert).
    Độ phức tạp: O(n) thời gian, O(1) bộ nhớ phụ.
    """
    n = len(orders)
    write = 0
    for read in range(n):
        if not is_cancelled(orders[read][1]):
            orders[write] = orders[read]
            write += 1
    # Cắt phần thừa ở đuôi (các đơn đã bị bỏ qua / đã hủy).
    del orders[write:]
    return n - write


def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự; trả về số đơn đã bỏ.

    - k <= 0: xóa sạch list, trả về số phần tử ban đầu.
    - k >= n: giữ nguyên, trả 0.
    - Ngược lại: sao chép k đơn cuối lên đầu (vị trí 0..k-1), rồi cắt phần thừa từ k trở đi.
    Sao chép theo chiều trước-sau là an toàn vì chỉ số đọc (n-k+i) luôn lớn hơn mọi chỉ số
    ghi đã thực hiện (<= i) khi n-k > 0, nên không ghi đè đơn chưa kịp đọc.
    Độ phức tạp: O(n) thời gian, O(1) bộ nhớ phụ.
    """
    n = len(orders)
    if k <= 0:
        removed = n
        del orders[:]
        return removed
    if k >= n:
        return 0
    start = n - k  # chỉ số đầu của đoạn k đơn cuối cần giữ
    for i in range(k):
        orders[i] = orders[start + i]
    del orders[k:]
    return n - k


def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất; trả về dòng thông báo."""
    removed_cancelled = remove_cancelled(orders)
    removed_old = keep_last(orders, k)
    remaining = len(orders)
    return (f"Đã xóa {removed_cancelled} đơn hủy, bỏ {removed_old} đơn cũ, "
            f"còn {remaining} đơn.")


if __name__ == "__main__":
    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])
