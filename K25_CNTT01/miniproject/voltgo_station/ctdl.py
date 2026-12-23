# ctdl.py - FR-01, FR-02 (Nhóm A, AI-0)
# Thư viện hàng đợi và ngăn xếp tự cài đặt bằng Node liên kết.
# C-02: lưu dữ liệu bằng các Node nối nhau, KHÔNG dùng list hay deque bên trong.


class _Node:
    """Node đơn liên kết dùng cho LinkedQueue và LinkedStack."""
    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi FIFO tự cài bằng Node liên kết (head, tail, _size)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    # --- Có sẵn ---
    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        cur = self.head
        while cur is not None:
            ket_qua.append(cur.value)
            cur = cur.next
        return ket_qua

    # --- HOAN_THIEN: FR-01 ---
    def enqueue(self, value):
        """Thêm phần tử vào cuối hàng O(1)."""
        moi = _Node(value)
        if self.tail is None:
            self.head = self.tail = moi
        else:
            self.tail.next = moi
            self.tail = moi
        self._size += 1

    def dequeue(self):
        """Lấy phần tử đầu hàng O(1); rỗng báo IndexError("hàng đợi rỗng")."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        gia_tri = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return gia_tri

    def size(self):
        """Trả về số phần tử O(1)."""
        return self._size

    def roi_hang(self, value):
        """
        Bỏ node đầu tiên có giá trị bằng value.
        Trả True nếu tìm thấy, False nếu không.
        Giữ đúng head, tail, _size ở mọi vị trí (đầu, giữa, cuối, duy nhất).
        """
        cur = self.head
        truoc = None
        while cur is not None:
            if cur.value == value:
                if truoc is None:
                    # Xoá node đầu
                    self.head = cur.next
                    if self.head is None:
                        self.tail = None
                else:
                    truoc.next = cur.next
                    if cur.next is None:
                        self.tail = truoc
                self._size -= 1
                return True
            truoc = cur
            cur = cur.next
        return False


class LinkedStack:
    """Ngăn xếp LIFO tự cài bằng Node liên kết (head là đỉnh, _size)."""

    def __init__(self):
        self.head = None
        self._size = 0

    # --- Có sẵn ---
    def is_empty(self):
        return self.head is None

    # --- HOAN_THIEN: FR-02 ---
    def push(self, value):
        """Thêm phần tử vào đỉnh O(1)."""
        self.head = _Node(value, self.head)
        self._size += 1

    def pop(self):
        """Lấy phần tử đỉnh O(1); rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        gia_tri = self.head.value
        self.head = self.head.next
        self._size -= 1
        return gia_tri

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        return self._size

    def clear(self):
        self.head = None
        self._size = 0
