# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | `code`, `title`, `artist`: `str` | `"Đã thêm: MÃ - TÊN - CA_SĨ"` (chuẩn hóa) | — |
| `count_by_artist(artist)` | `artist`: `str` | số nguyên `int` (số bài của ca sĩ) | `0` khi ca sĩ không có bài hoặc danh sách trống |
| `remove_by_artist(artist)` | `artist`: `str` | `"Đã bỏ N bài của Tên."` | `"Không có bài nào của Tên."` khi count = 0 (kể cả danh sách trống) |
| `to_lines()` | — | `["1. ...", "2. ...", ...]` | `["Danh sách phát đang trống."]` khi rỗng |

Chuẩn hóa đầu vào: `code.strip().upper()`, `title.strip()`, `artist.strip().title()`. Tên ca sĩ trong thông báo trả về luôn dùng dạng đã chuẩn hóa.

## 2. Giải pháp cho remove_by_artist

- **Node cần giữ khi duyệt:** giữ `prev` (node cuối cùng chưa bị gỡ trước `current`) và `current` (node đang xét). Khi gỡ `current`, chỉ cần `prev` để nối `prev.next = current.next`.
- **Sau khi gỡ một node, con trỏ duyệt có bước tiếp không?** `current` luôn bước sang `current.next`. Nhưng `prev` **chỉ** bước tiếp khi `current` không bị gỡ; nếu `current` bị gỡ thì `prev` giữ nguyên, vì node mới nằm sau `current` (còn nguyên) vẫn cần được kiểm tra với cùng một `prev`. Điều này xử lý đúng trường hợp nhiều bài liền nhau.
- **Cách xử lý các bài ở đầu danh sách:** dùng một vòng `while` riêng trước khi duyệt chính: trong khi `head` khớp ca sĩ, gán `head = head.next`. Vì các bài ở đầu có thể liên tiếp, vòng lặp này gỡ sạch hết các nút đầu khớp, sau đó `head` trỏ về nút đầu tiên không khớp (hoặc `None`).
- **Nơi xác định lại `tail`:** (1) nếu sau khi gỡ đầu mà `head` thành `None` → `tail = None`; (2) trong vòng duyệt, khi gỡ một `current` mà `current.next is None` (current là tail) → gán `tail = prev`.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

Danh sách ban đầu:
`ZM001 - Hoàng Lan <-> ZM002 - Hoàng Lan <-> ZM003 - Minh Khôi <-> ZM004 - Hoàng Lan <-> ZM005 - Thu An <-> ZM006 - Thu An` (liên kết đơn, chỉ next)

| Bước | Con trỏ duyệt đang xét | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | head (vòng gỡ đầu) | ZM001 Hoàng Lan | Gỡ (head) | head=ZM002, ... |
| 2 | head (vòng gỡ đầu) | ZM002 Hoàng Lan | Gỡ (head) | head=ZM003, ... |
| 3 | prev=ZM003, current=ZM003 | ZM003 Minh Khôi | Giữ | prev=ZM003, current=ZM004 |
| 4 | prev=ZM003, current=ZM004 | ZM004 Hoàng Lan | Gỡ | prev.next=ZM005, current=ZM005, prev=ZM003 |
| 5 | prev=ZM003, current=ZM005 | ZM005 Thu An | Giữ | prev=ZM005, current=ZM006 |
| 6 | prev=ZM005, current=ZM006 | ZM006 Thu An | Giữ | prev=ZM006, current=None |

Kết quả: `ZM003 - Minh Khôi <-> ZM005 - Thu An <-> ZM006 - Thu An`, `head=ZM003`, `tail=ZM006`, `size=3`, bỏ được 3 bài.

## 4. Mã giả của remove_by_artist

```
remove_by_artist(artist):
    artist = chuẩn hóa(artist)          # strip + title
    count = 0
    # Gỡ các nút khớp liên tiếp ở đầu
    while head khác None và artist_of(head) == artist:
        head = head.next
        count += 1
        size -= 1
    if head == None:
        tail = None
    else:
        prev = head
        current = head.next
        while current khác None:
            if artist_of(current) == artist:
                prev.next = current.next   # gỡ current
                count += 1
                size -= 1
                if current.next == None:   # current là tail
                    tail = prev
                current = current.next
                # prev giữ nguyên
            else:
                prev = current
                current = current.next
    if count == 0:
        return "Không có bài nào của artist."
    return "Đã bỏ {count} bài của artist."
```

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(1) | Thêm trực tiếp qua `tail`, không duyệt. |
| `count_by_artist` | O(n) | Duyệt hết danh sách một lần. |
| `remove_by_artist` | O(n) | Một lần duyệt, gỡ ngay trên danh sách, không tạo danh sách mới. |
| `to_lines` | O(n) | Duyệt để xây dựng list các dòng. |

Cách "tìm và bỏ một bài" lặp lại nhiều lần (gọi `remove_by_artist` một bài/lần) tốn O(n²) trong trường hợp xấu nhất, vì mỗi lần quét lại từ đầu. Thuật toán trên gỡ hết trong một lần duyệt O(n), tối ưu hơn.
