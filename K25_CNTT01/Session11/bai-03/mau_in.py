from __future__ import annotations

"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo.

Mẫu in chứa biến trong ngoặc như {ten_khach}, [ma_don], (tong_tien). Các cặp ngoặc (), [], {} phải mở, đóng đúng cặp,
đúng thứ tự. Phần nằm giữa hai dấu nháy kép "..." là văn bản in nguyên, ngoặc trong đó không tính.
Kiểm tra dùng LinkedStack (danh sách liên kết, đỉnh ở head); không dùng list Python làm ngăn xếp.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next: Node | None = None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết: đỉnh là head."""

    def __init__(self):
        self.head: Node | None = None
        self._size = 0

    def push(self, value):
        """Đặt value lên đỉnh (O(1))."""
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        """Phần tử ở đỉnh, không lấy ra; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def is_empty(self):
        """True nếu rỗng."""
        return self.head is None

    def size(self):
        """Số phần tử, không duyệt."""
        return self._size


def check_template(text):
    """Kiểm tra mẫu in (vị trí đếm từ 1 theo ký tự của text). Hợp lệ trả None; không thì trả về thông báo lỗi ĐẦU TIÊN gặp khi đọc
    từ trái sang phải:
      - "Vị trí <p>: dấu '<c>' không có dấu mở"
      - "Vị trí <p>: dấu '<c>' không khớp với '<o>' ở vị trí <q>"
      - hết chuỗi còn nháy kép mở: "Vị trí <q>: dấu nháy kép chưa được đóng"
      - hết chuỗi còn ngoặc mở: "Vị trí <q>: dấu '<o>' chưa được đóng" (ngoặc mở gần cuối nhất)."""
    stack = LinkedStack()
    in_quotes = False
    quote_pos = 0

    for i, char in enumerate(text, 1):
        if char == '"':
            if not in_quotes:
                in_quotes = True
                quote_pos = i
                stack.push(('"', i))
            else:
                in_quotes = False
                stack.pop()
        elif not in_quotes:
            if char in '([{':
                stack.push((char, i))
            elif char in ')]}':
                if stack.is_empty():
                    return f"Vị trí {i}: dấu '{char}' không có dấu mở"
                top_char, top_pos = stack.peek()
                if PAIRS[char] != top_char:
                    return f"Vị trí {i}: dấu '{char}' không khớp với '{top_char}' ở vị trí {top_pos}"
                stack.pop()

    if in_quotes:
        return f"Vị trí {quote_pos}: dấu nháy kép chưa được đóng"
    if not stack.is_empty():
        top_char, top_pos = stack.peek()
        return f"Vị trí {top_pos}: dấu '{top_char}' chưa được đóng"
    return None


def is_balanced(text):
    """True nếu check_template(text) không báo lỗi."""
    return check_template(text) is None


def clean(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu; rỗng hoặc dài hơn 200 ký tự báo ValueError("Mẫu in phải có từ 1 đến 200 ký tự")."""
    text = text.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")
    return text


def add_template(templates, text):
    """Thêm mẫu hợp lệ vào list templates, trả về mẫu; mẫu lỗi báo ValueError(<thông báo của check_template>)."""
    cleaned = clean(text)
    error = check_template(cleaned)
    if error is not None:
        raise ValueError(error)
    templates.append(cleaned)
    return cleaned


def make_templates():
    """Có sẵn. Các mẫu đang dùng."""
    return ["Khách: {ten_khach} - Đơn [ma_don]", "Tổng tiền: (tong_tien) đồng", 'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}']
