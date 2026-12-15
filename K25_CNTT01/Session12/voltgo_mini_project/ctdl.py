"""
ctdl.py - Thư viện hàng đợi và ngăn xếp tự cài (FR-01, FR-02)
Ràng buộc C-02: lưu dữ liệu bằng các Node nối nhau, không dùng list/deque bên trong cấu trúc.
"""


class Node:
    """Node đơn giản dùng để nối dữ liệu trong hàng đợi và ngăn xếp."""

    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    """Hàng đợi liên kết.

    Thuộc tính: head, tail, _size.
    Phương thức có sẵn: is_empty, peek, to_list.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    # Có sẵn
    def is_empty(self):
        return self._size == 0

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        result = []
        cur = self.head
        while cur is not None:
            result.append(cur.value)
            cur = cur.next
        return result

    # HOAN_THIEN: cài đặt các phương thức dưới đây
    def enqueue(self, value):
        """Thêm phần tử vào cuối hàng đợi, O(1)."""
        node = Node(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy phần tử đầu hàng đợi, O(1).
        Rỗng ném IndexError("hàng đợi rỗng").
        """
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        """Trả số phần tử, O(1)."""
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị bằng value.

        Trả True nếu tìm thấy và xoá, False nếu không tìm thấy.
        Giữ đúng head, tail, _size ở mọi vị trí (đầu, giữa, cuối, duy nhất).
        """
        cur = self.head
        prev = None
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    # Xoá node đầu
                    self.head = cur.next
                    if self.head is None:
                        self.tail = None
                else:
                    prev.next = cur.next
                    if cur.next is None:
                        self.tail = prev
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False


class LinkedStack:
    """Ngăn xếp liên kết, head là đỉnh.

    Thuộc tính: head, _size.
    Phương thức có sẵn: is_empty.
    """

    def __init__(self):
        self.head = None
        self._size = 0

    # Có sẵn
    def is_empty(self):
        return self._size == 0

    # HOAN_THIEN: cài đặt các phương thức dưới đây
    def push(self, value):
        """Thêm phần tử vào đỉnh ngăn xếp, O(1)."""
        node = Node(value)
        node.next = self.head
        self.head = node
        self._size += 1

    def pop(self):
        """Lấy phần tử đỉnh, O(1). Rỗng ném IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        """Xem phần tử đỉnh không lấy ra, O(1). Rỗng ném IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        """Trả số phần tử, O(1)."""
        return self._size

    def clear(self):
        """Trống ngăn xếp, O(1)."""
        self.head = None
        self._size = 0
