# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | `price`: `int`, `percent`: `int` | `int` (đã làm tròn xuống nghìn, >= 1000) | `percent` ngoài 1..90: `ValueError("Phần trăm giảm phải từ 1 đến 90.")`; giá sau giảm < 1000: trả về `1000` |
| `apply_discount_in_place(prices, percent)` | `prices`: `list[int]`, `percent`: `int` | `None` (sửa trực tiếp `prices`) | `prices == []`: không đổi, trả về `None`; `percent` sai (khi `prices` khác rỗng): `ValueError` |
| `discounted_copy(prices, percent)` | `prices`: `list[int]`, `percent`: `int` | `list[int]` mới (giữ nguyên `prices`) | `prices == []`: trả về `[]`; `percent` sai (khi `prices` khác rỗng): `ValueError` |
| `total_after_discount(prices, percent)` | `prices`: `list[int]`, `percent`: `int` | `int` (tổng giá sau giảm) | `prices == []`: trả về `0`; `percent` sai (khi `prices` khác rỗng): `ValueError` |

## 2. Công thức làm tròn xuống đến nghìn đồng

Công thức số nguyên: `max(1000, (price * (100 - percent) // 100000) * 1000)`.

| Giá gốc | Giảm 15% | Sau làm tròn |
|---|---|---|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

## 3. Hình các list trong bộ nhớ sau mỗi hàm

- `apply_discount_in_place(prices, 15)`: **1 list** trong bộ nhớ (`prices` trỏ tới list đó, đã bị ghi đè).
- `preview = discounted_copy(prices, 15)`: **2 list** (`prices` -> list gốc, `preview` -> list mới).
- `total_after_discount(prices, 15)`: **1 list** (`prices` -> list gốc, không tạo list mới).

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `discounted_price` | O(1) | O(1) |
| `apply_discount_in_place` | O(n) | O(1) |
| `discounted_copy` | O(n) | O(n) |
| `total_after_discount` | O(n) | O(1) |

Với 200.000 sản phẩm, `discounted_copy` tạo thêm 200.000 phần tử.

Vì sao màn hình "Áp dụng" không dùng discounted_copy rồi gán đè: Tạo bản sao tốn thêm O(n) bộ nhớ (200.000 phần tử) không cần thiết và nếu chỗ khác giữ tham chiếu tới list cũ thì gán biến mới sẽ không cập nhật được list cũ.

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không

- Trong `discounted_copy` với 200.000 sản phẩm, phép kiểm tra `percent` chạy **200.000 lần** (mỗi lần O(1), không đổi Big-O vẫn là O(n)).
- Nếu `percent` sai, `apply_discount_in_place` **không** để lại list bị giảm dở dang vì lỗi `ValueError` xảy ra ngay ở phần tử đầu tiên (`i = 0`) trước khi ghi đè phần tử nào.
