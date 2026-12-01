# Phân tích và thiết kế: quầy thu ngân Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hai quầy | Chọn `1` (str) | `Quầy 1: ...`, `Quầy 2: ...` | Quầy rỗng in `None` |
| 2. Khách vào quầy | Chọn `2`, quầy `1`/`2` (str) | `Khách số <số> vào quầy <k>.` | Quầy sai (`3`, `0`, `a`, rỗng): `Lỗi: Quầy phải là 1 hoặc 2` |
| 3. Đóng quầy 2 | Chọn `3`, giải pháp `1`/`2` (str) | `Đã chuyển <k> khách sang quầy 1.` | Quầy 2 rỗng: chuyển `0` khách; chọn sai: `Lựa chọn không hợp lệ.` |
| 4. Phục vụ khách | Chọn `4`, quầy `1`/`2` (str) | `Quầy <k> phục vụ khách số <số>.` | Quầy sai: `Lỗi: Quầy phải là 1 hoặc 2`; quầy trống: `Lỗi: Quầy <k> không có khách` |
| 5. Đo so sánh | Chọn `5` (str) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | — |
| 6. Thoát | Chọn `6` (str) | `Co.opmart cảm ơn quý khách!` | Nhập ngoài 1–6: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `store = make_store()`.
2. Lặp vô hạn: in menu (`1..6`), đọc lựa chọn.
3. Rẽ nhánh xử lý 1–5 (bọc `try/except ValueError` cho chức năng 2, 4); chọn `6` thì chào và thoát; chọn khác thì báo lỗi rồi lặp lại.

## 3. Hai giải pháp

### Giải pháp 1 (`merge_v1` — Chèn từng node từ đầu quầy 1)

- **Ý tưởng**: Tách lần lượt từng node đầu của `b`, duyệt từ `a.head` để tìm đúng vị trí tăng dần rồi chèn vào `a`; cập nhật `a.head`, `a.tail`, cuối cùng đặt `b.tail = None`.
- **Sơ đồ con trỏ mẫu** (`a: 101->104->105->109`, `b: 103->106->...`):
  - Tách `103` khỏi `b` (`b.head -> 106`), duyệt `a` dừng tại `101`, nối `103 -> 104`, `101 -> 103`.
- **Mã giả**:
  ```text
  while b.head != None:
      tách node = b.head
      nếu a.head == None hoặc node.value < a.head.value: chèn đầu, cập nhật a.head (và a.tail nếu rỗng)
      ngược lại: duyệt prev từ a.head đến khi prev.next.value >= node.value, chèn sau prev, cập nhật a.tail nếu ở cuối
  b.tail = None
  ```
- **Số node đi qua**: Mỗi node trong `m` node của `b` có thể duyệt tối đa `n + m` node của `a` -> O(m(n + m)), khi `n ≈ m` là **O(n²)**.

### Giải pháp 2 (`merge_v2` — Gộp hai con trỏ)

- **Ý tưởng**: Dùng hai con trỏ `pa = a.head`, `pb = b.head` đi song song một lượt, luôn nối node nhỏ hơn vào `tail` của chuỗi kết quả, rồi nối phần còn lại; không tạo node mới.
- **Sơ đồ con trỏ mẫu** (`a: 101->104->...`, `b: 103->106->...`):
  - `101 <= 103`: `head = tail = 101`, `pa -> 104`.
  - `104 > 103`: `101.next = 103`, `tail = 103`, `pb -> 106`.
- **Mã giả**:
  ```text
  nếu b.head == None: trả về 0
  chọn head từ min(pa, pb) (nếu a rỗng chọn pb)
  while pa != None và pb != None: nối node nhỏ hơn vào tail, tiến con trỏ tương ứng
  nối phần còn lại của pa (tail = a.tail) hoặc pb (duyệt đến cuối để lấy tail và đếm)
  gán a.head, a.tail; đặt b.head = b.tail = None
  ```
- **Số node đi qua**: Mỗi node của `a` và `b` chỉ xét đúng 1 lần -> **n + m** node, độ phức tạp **O(n + m)**.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(m(n + m)) (chậm, 108.17 ms ở n=2000) | O(n + m) (rất nhanh, 0.13 ms ở n=2000) |
| Bộ nhớ phụ | O(1) | O(1) |
| Độ dễ đọc | Dễ hiểu (chèn từng phần tử) | Khá rõ (cần chú ý con trỏ `head`, `tail`) |
| Dễ bảo trì | Dễ | Trung bình |
| Phù hợp ngày đông khách | Không (lag khi hàng nghìn khách) | Rất phù hợp (200.000 khách < 1 giây) |

Phiên bản Python, máy đo: Python 3.14.5, Windows.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500 | 6.21 | 0.03 |
| 1.000 | 31.24 | 0.14 |
| 2.000 | 108.17 | 0.13 |

Lựa chọn và lý do: Chọn **Giải pháp 2** vì đạt O(n + m) và O(1) bộ nhớ phụ, giữ nguyên node và đáp ứng tốt tải lớn (200.000 khách dưới 1 giây).
