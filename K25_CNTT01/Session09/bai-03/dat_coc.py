"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        n = 0
        current = self.head
        while current is not None:
            n += 1
            current = current.next
        return n

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.count():
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index > self.count():
            raise IndexError("Chỉ số ngoài phạm vi")
        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
        elif index == self.count():
            self.tail.next = new_node
            self.tail = new_node
        else:
            current = self.head
            for _ in range(index - 1):
                current = current.next
            new_node.next = current.next
            current.next = new_node

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.count():
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            value = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return value
        current = self.head
        for _ in range(index - 1):
            current = current.next
        value = current.next.value
        current.next = current.next.next
        if current.next is None:
            self.tail = current
        return value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    if not (len(code) == 5 and code[:2] == "KH" and code[2:].isdigit()):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError("Khách %s đã có trong danh sách" % code)
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    try:
        pos = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")
    if pos < 1 or pos > largest:
        raise ValueError("Vị trí phải từ 1 đến %d" % largest)
    return pos


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return (code, customers.count())


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    largest = customers.count() + 1
    pos = parse_position(position_text, largest)
    customers.insert_at(pos - 1, code)
    return (code, pos)


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    if customers.count() == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    largest = customers.count()
    pos = parse_position(position_text, largest)
    code = customers.remove_at(pos - 1)
    return (code, pos)


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    largest = customers.count()
    start = parse_position(start_text, largest)
    result = []
    current = customers.head
    index = 1
    while current is not None and index < start:
        current = current.next
        index += 1
    count_on_page = 0
    while current is not None and count_on_page < PAGE_SIZE:
        result.append((index, current.value))
        current = current.next
        index += 1
        count_on_page += 1
    return result
