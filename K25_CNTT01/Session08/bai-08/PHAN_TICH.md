# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?

Sau `play_first()`, `current` trỏ tới node `ZM001` (head). Sau `next_song()`, `current` trỏ tới node `ZM002`.  
Phương thức `prev_song()` của mã hiện tại đang dời theo liên kết **`next`** (vì nó chép nguyên lệnh từ `next_song`: `self.current = self.current.next`), nên từ `ZM002` nó nhảy sang **`ZM003`** thay vì lùi về `ZM001`.

## 2. Dòng lệnh cần sửa trong prev_song

Thay dòng:
```python
self.current = self.current.next
```
thành:
```python
self.current = self.current.prev
```
để lùi ngược theo liên kết `prev`.

## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?

Lần bấm "Bài trước" thứ hai xảy ra sau khi `current` đã bị nhảy sai sang `ZM003` (do lần trước dùng sai liên kết `next`). Lúc đó `current` đang ở `ZM003` (node cuối, `current.next is None`).  
Sau lệnh gán `self.current = self.current.next`, `current.next` là `None`, nên `current` thành `None`.  
Dòng `return "Đang phát: " + self.current.value` báo `AttributeError: 'NoneType' object has no attribute 'value'` vì `self.current` là `None`, không có thuộc tính `value`.

## 4. Vì sao phải kiểm tra biên trước khi dời current?

Sau khi lỗi xảy ra, `current = None`, trình phát **không còn biết** bài đang phát là bài nào (mất dấu con trỏ).  
Phải kiểm tra biên **trước khi** dời `current` (ví dụ `if self.current.next is None`) để không gán `current = None` và không gây `AttributeError`. Nếu kiểm tra sau thì đã quá muộn — `current` đã bị thay thế bằng `None`.

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current

- Đang ở bài cuối: `self.current.next is None`
- Đang ở bài đầu: `self.current.prev is None`

Không cần dùng `head` hay `tail` — chỉ cần nhìn vào con trút `current` của node hiện tại.

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?

Trình phát mới mở: `current` là `None` (chưa phát bài nào).  
`next_song()` của mã hiện tại thực hiện `self.current = self.current.next`, tức là truy cập thuộc tính `.next` trên `None` → báo `AttributeError: 'NoneType' object has no attribute 'next'` ở dòng gán `current`.

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?

Hiện tại: `self.current = self.head` (gán `None`), sau đó `self.current.value` báo `AttributeError: 'NoneType' object has no attribute 'value'`.  
Sửa: kiểm tra `if self.head is None: return "Danh sách phát đang trống."` **trước** khi gán `self.current = self.head`.

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?

Mỗi lần bấm nút tốn **O(1)** bước (cố định), dù danh sách có 3 bài hay 3.000 bài — chỉ cần truy cập trực tiếp qua con trút `prev`/`next` của node hiện tại.  
Nếu là danh sách liên kết **đơn**, nút "Bài trước" tốn **O(n)** bước: vì không có con trút `prev`, phải duyệt từ `head` để tìm node đứng ngay trước `current`, nên thời gian tỉ lệ với số bài.

## Bảng trạng thái (kết quả chạy đúng)

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 | Đã ở bài đầu, không thể lùi. |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| next_song() | ZM002 | ZM003 | Đang phát: ZM003 |
| next_song() ở ZM003 | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp. |
| next_song() ở ZM003 | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp. |
| in current.value | ZM003 | ZM003 | Bài đang phát: ZM003 |
| next_song() (mới, current=None) | None | None | Chưa phát bài nào. |
| play_first() (danh sách rỗng) | None | None | Danh sách phát đang trống. |
