"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    @staticmethod
    def _artist_of(node):
        """Lấy tên ca sĩ từ giá trị node (phần sau dấu " - " cuối cùng)."""
        return node.value.rsplit(" - ", 1)[1]

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        artist = artist.strip().title()
        value = f"{code} - {title} - {artist}"
        node = Node(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1
        return "Đã thêm: " + value

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        artist = artist.strip().title()
        count = 0
        current = self.head
        while current is not None:
            if self._artist_of(current) == artist:
                count += 1
            current = current.next
        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        artist = artist.strip().title()
        count = 0

        # Gỡ các nút khớp liên tiếp ngay ở đầu danh sách (head có thể đổi nhiều lần).
        while self.head is not None and self._artist_of(self.head) == artist:
            self.head = self.head.next
            count += 1
            self.size -= 1

        if self.head is None:
            self.tail = None
        else:
            prev = self.head
            current = self.head.next
            while current is not None:
                if self._artist_of(current) == artist:
                    # Gỡ nút current: nối prev trực tiếp sang current.next.
                    prev.next = current.next
                    count += 1
                    self.size -= 1
                    if current.next is None:
                        # current là tail, dời tail về prev.
                        self.tail = prev
                    current = current.next
                    # prev giữ nguyên: node sau current vẫn cần kiểm tra chống prev.
                else:
                    prev = current
                    current = current.next

        if count == 0:
            return "Không có bài nào của " + artist + "."
        return "Đã bỏ " + str(count) + " bài của " + artist + "."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f"{index}. {current.value}")
            index += 1
            current = current.next
        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
