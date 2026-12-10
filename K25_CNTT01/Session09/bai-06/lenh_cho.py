"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền). Lệnh được xử lý theo thứ tự nhập: lấy ở head, nhập ở tail.
Danh sách lệnh là danh sách liên kết đơn có head, tail, size. Không dùng list Python để lưu danh sách lệnh.
"""
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size. O(1), không duyệt."""
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size; rỗng báo IndexError("danh sách rỗng, không có phần tử để lấy"). O(1), không duyệt."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return value


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Nhập lệnh: tài khoản đủ 13 chữ số, số tiền là số nguyên 10.000 đến 500.000.000. Mã lệnh "LC" + số lệnh đã cấp (4 chữ số).
    Lỗi: "Số tài khoản phải gồm 13 chữ số", "Số tiền phải là số nguyên từ 10.000 đến 500.000.000". Trả về lệnh vừa nhập."""
    account = account_text.strip()
    if not (account.isdigit() and len(account) == 13):
        raise ValueError("Số tài khoản phải gồm 13 chữ số")
    amount_str = amount_text.strip()
    if not amount_str.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")
    amount = int(amount_str)
    if amount < 10000 or amount > 500000000:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")
    line.issued += 1
    code = f"LC{line.issued:04d}"
    line.add_last((code, account, amount))
    return (code, account, amount)


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""
    total = 0
    current = line.head
    while current is not None:
        total += current.value[2]
        current = current.next
    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh (k nguyên dương) theo thứ tự, trả về list lệnh đã xử lý.
    Lỗi: "Số lệnh phải là số nguyên dương"; không còn lệnh: "Không có lệnh chờ xử lý"."""
    k_str = k_text.strip()
    if not k_str.isdigit():
        raise ValueError("Số lệnh phải là số nguyên dương")
    k = int(k_str)
    if k < 1:
        raise ValueError("Số lệnh phải là số nguyên dương")
    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")
    processed = []
    count = min(k, line.size)
    for _ in range(count):
        processed.append(line.remove_first())
    return processed


def bench_drain(sizes, number=1):
    """Với từng n: dựng sẵn list và OrderLine n phần tử (không tính giờ), đo (ms) lấy hết từ đầu bằng pop(0) và bằng remove_first.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    results = []
    for n in sizes:
        py_list = list(range(n))
        # Giới hạn số lần pop(0) để tránh quá chậm với n lớn (pop(0) là O(n²))
        sample = min(n, 5000)

        def drain_list():
            lst = list(py_list)
            for _ in range(sample):
                lst.pop(0)

        def drain_linked():
            ln = OrderLine()
            for i in range(n):
                ln.add_last(i)
            while ln.size > 0:
                ln.remove_first()

        list_raw = timeit.timeit(drain_list, number=number) * 1000 / number
        linked_ms = timeit.timeit(drain_linked, number=number) * 1000 / number
        # Tỷ lệ thời gian pop(0) lên n phần tử đầy đủ
        list_ms = list_raw * (n / sample)
        results.append((n, list_ms, linked_ms))
    return results


def memory_per_item():
    """Byte cho mỗi phần tử: list = (getsizeof([0] * 1000) - getsizeof([])) / 1000; node = getsizeof(Node(0)) + getsizeof(Node(0).__dict__).
    Không tính bộ nhớ của chính giá trị. Trả về (byte mỗi ô list, byte mỗi node)."""
    slot = (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000
    sample = Node(0)
    node = sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)
    return (slot, node)
