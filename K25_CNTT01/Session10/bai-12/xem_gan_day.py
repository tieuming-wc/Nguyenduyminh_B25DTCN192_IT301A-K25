"""Mục "Sản phẩm đã xem gần đây" trên ứng dụng Tiki, dùng deque có giới hạn."""


from collections import deque


class RecentlyViewed:
    """Giữ tối đa limit sản phẩm đã xem gần nhất, mới nhất trước; xem lại sản phẩm đã có thì đưa nó lên đầu."""

    def __init__(self, limit):
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")
        self._items = deque(maxlen=limit)          # mới nhất ở bên trái

    def view(self, product):
        """Ghi nhận khách vừa xem product (mã đã bỏ khoảng trắng hai đầu và đổi sang chữ in hoa)."""
        # Bẫy 2: chuẩn hóa mã (bỏ khoảng trắng hai đầu, in hoa); bỏ qua mã rỗng.
        code = product.strip().upper()
        if not code:
            return

        # Bẫy 1: nếu sản phẩm đã có, xóa lần cũ rồi đưa lên đầu (bên trái).
        # Kiểm tra thành viên O(N), xóa O(N), appendleft O(1).
        if code in self._items:
            self._items.remove(code)  # O(N)

        self._items.appendleft(code)  # O(1); maxlen tự pop phần tử cũ nhất (bên phải) nếu đầy

    def items(self):
        """List mã sản phẩm, mới nhất trước."""
        # Duyệt deque từ trái sang phải = từ mới nhất đến cũ nhất. O(N).
        return list(self._items)

    def set_limit(self, limit):
        """Đổi giới hạn; giới hạn nhỏ hơn thì chỉ giữ các sản phẩm mới nhất."""
        # Cùng quy tắc kiểm tra như __init__.
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")
        # maxlen của deque không thay đổi được sau khi tạo -> phải tạo deque mới.
        # Giữ các sản phẩm mới nhất (bên trái) theo giới hạn mới. O(N).
        self._items = deque(list(self._items)[:limit], maxlen=limit)

    def clear(self):
        """Xóa toàn bộ lịch sử xem."""
        self._items.clear()  # O(N)


if __name__ == "__main__":
    history = RecentlyViewed(3)
    for product in ("SP01", "sp02", " SP03 ", "SP04", "SP02", "   "):
        history.view(product)
        print(f"Xem {product!r:9} -> {history.items()}")
    history.set_limit(2)
    print("Giới hạn 2:", history.items())
    history.set_limit(5)
    history.view("SP09")
    print("Giới hạn 5, xem SP09:", history.items())
