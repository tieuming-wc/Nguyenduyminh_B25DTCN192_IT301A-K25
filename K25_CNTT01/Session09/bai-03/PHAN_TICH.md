# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem toàn bộ | — | `KH101 -> KH102 -> ... -> None`<br>`Tổng: <n> khách` | — |
| 1. Xem một trang | `Từ vị trí:` (chuỗi) | `<vị trí>. <mã>` trên mỗi dòng (tối đa 3) | `Lỗi: Vị trí phải là số nguyên`<br>`Lỗi: Vị trí phải từ 1 đến <n>`<br>`Lựa chọn không hợp lệ.` (nếu chọn khác 1/2) |
| 2. Khách đặt cọc | `Mã khách:` (chuỗi) | `Đã nhận cọc của <mã>, vị trí <n>.` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>`Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn ưu tiên | `Mã khách:` (chuỗi), `Vị trí:` (chuỗi) | `Đã chèn <mã> vào vị trí <n>.` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>`Lỗi: Khách <mã> đã có trong danh sách`<br>`Lỗi: Vị trí phải là số nguyên`<br>`Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4. Hủy suất | `Vị trí:` (chuỗi) | `Đã hủy suất của <mã> (vị trí <n>).` | `Lỗi: Danh sách đặt cọc đang trống`<br>`Lỗi: Vị trí phải là số nguyên`<br>`Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | — | `Đã lưu danh sách đặt cọc. Tạm biệt!` | — |
| Menu chính sai | `Chọn chức năng (1-5):` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
BẮT ĐẦU
  customers = make_list()  // KH101..KH105
  LẶP:
    In menu chính
    Đọc lựa chọn (1-5)
    Nếu lựa chọn không phải số 1-5:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
      Tiếp tục lặp
    Nếu lựa chọn = 1 (Xem danh sách):
      In menu phụ: 1. Toàn bộ / 2. Một trang 3 khách
      Đọc lựa chọn phụ
      Nếu = 1: In customers.to_text(), In "Tổng: <n> khách"
      Nếu = 2:
        Đọc "Từ vị trí: "
        Gọi page(customers, start_text)
        In từng dòng "<vị trí>. <mã>"
        Nếu ValueError: In "Lỗi: <thông báo>"
      Nếu khác: In "Lựa chọn không hợp lệ."
    Nếu lựa chọn = 2 (Khách đặt cọc):
      Đọc "Mã khách: "
      Gọi deposit(customers, text)
      In "Đã nhận cọc của <mã>, vị trí <n>."
      Nếu ValueError: In "Lỗi: <thông báo>"
    Nếu lựa chọn = 3 (Chèn khách ưu tiên):
      Đọc "Mã khách: "
      Gọi check_code(customers, text)   // kiểm tra mã trước
      Nếu ValueError: In "Lỗi: <thông báo>", quay lại đầu vòng lặp
      Đọc "Vị trí: "
      Gọi prioritize(customers, text, position_text)
      In "Đã chèn <mã> vào vị trí <n>."
      Nếu ValueError: In "Lỗi: <thông báo>"
    Nếu lựa chọn = 4 (Hủy suất):
      Đọc "Vị trí: "
      Gọi cancel_at(customers, position_text)
      In "Đã hủy suất của <mã> (vị trí <n>)."
      Nếu ValueError: In "Lỗi: <thông báo>"
    Nếu lựa chọn = 5 (Thoát):
      In "Đã lưu danh sách đặt cọc. Tạm biệt!"
      KẾT THÚC
```

## 3. Sơ đồ con trỏ khi chèn, hủy

### Chèn vào vị trí 1 (index 0)
```
Trước:  head → [A] → [B] → [C] → None
                         tail

Sau:    head → [X] → [A] → [B] → [C] → None
                        tail (không đổi)
- X.next = head_cũ (A)
- head = X
- tail giữ nguyên (trừ khi danh sách ban đầu rỗng: tail = X)
```

### Chèn vào vị trí giữa (index k, 0 < k < count)
```
Trước:  head → [A] → [B] → [C] → [D] → None
                         tail

Chèn X ở index 2 (sau B, trước C):

Sau:    head → [A] → [B] → [X] → [C] → [D] → None
                         tail
- Tìm node tại index-1 (B) bằng cách đi qua k-1 node
- X.next = B.next (C)
- B.next = X
- head, tail không đổi
```

### Chèn vào vị trí n + 1 (index = count, sau tail)
```
Trước:  head → [A] → [B] → [C] → None
                      tail

Sau:    head → [A] → [B] → [C] → [X] → None
                           tail
- tail_cũ.next = X
- tail = X
- head không đổi
```

### Hủy vị trí n (index = count - 1, xóa tail)
```
Trước:  head → [A] → [B] → [C] → None
                      tail

Sau:    head → [A] → [B] → None
              tail
- Tìm node tại index-1 (B) bằng cách đi qua k-1 node
- B.next = C.next (None)
- tail = B
- head không đổi
```

### Danh sách rỗng, chèn node đầu tiên
```
Trước:  head = None, tail = None

Sau:    head → [X] → None
        tail ─────────┘
- head = X, tail = X
```

### Danh sách chỉ còn 1 node, hủy node đó
```
Trước:  head → [X] → None
        tail ─────────┘

Sau:    head = None, tail = None
- head = head.next (None)
- tail = None
```

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `count()` | count (duyệt toàn bộ) | O(n) |
| `add_last()` | 0 (dùng tail trực tiếp) | O(1) |
| `get(k)` | k (từ head đến index k) | O(k) |
| `insert_at(k)` | k-1 (tìm node phía trước) hoặc 0 (head/tail) | O(k) |
| `remove_at(k)` | k-1 (tìm node phía trước) hoặc 0 (head) | O(k) |
| `page(start)` | start-1 + PAGE_SIZE (di chuyển đến start, rồi đọc tối đa 3) | O(start + 3) = O(n) |

**Chèn ở vị trí 1:**
- Danh sách liên kết đơn: O(1) — chỉ thay đổi `head` và `new_node.next`, không cần di chuyển node nào.
- List Python: O(n) — phải dời tất cả n phần tử hiện có sang phải 1 ô để tạo chỗ cho phần tử mới ở index 0.

## 5. So với list Python

| Thao tác | Danh sách liên kết đơn | List Python |
|---|---|---|
| Thêm cuối | O(1) (có tail) | O(1) amortized |
| Chèn đầu | O(1) | O(n) (dời toàn bộ phần tử) |
| Chèn giữa/cuối | O(k) (duyệt đến vị trí) | O(n-k) (dời phần tử sau vị trí) |
| Xóa đầu | O(1) | O(n) |
| Xóa cuối | O(1) (có tail) | O(1) |
| Truy cập phần tử thứ k | O(k) | O(1) |

**Lợi ích của danh sách liên kết đơn có head, tail:** Chèn/xóa ở đầu hoặc cuối không tốn O(n) để dời các phần tử, phù hợp cho ứng dụng đặt cọc nơi thao tác chèn/hủy xuất hiện thường xuyên ở vị trí đầu/cuối danh sách.
