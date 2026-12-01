# Phân tích và thiết kế: báo cáo ca Petrolimex

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem nhật ký | `1` (str) | `<mã> \| <nhiên liệu> \| <số lít> lít` | Rỗng: `Nhật ký trống.` |
| 2. Ghi lần bơm | `2`, nhiên liệu, số lít (str) | `Đã ghi <mã>: <nhiên liệu> <lít> lít.` | Sai nhiên liệu: `Lỗi: Nhiên liệu phải là RON95, E5 hoặc DO`; sai lít: `Lỗi: Số lít phải từ 0.1 đến 200, tối đa 1 chữ số thập phân` |
| 3. Báo cáo ca | `3`, ngưỡng lít (str) | Tổng 3 loại, `Lần bơm nhiều nhất`, `Từ <ngưỡng> lít trở lên` | Sai ngưỡng: `Lỗi: Số lít phải từ 0.1 đến 200, tối đa 1 chữ số thập phân`; rỗng: `Không có` |
| 4. Đo so sánh | `4` (str) | Bảng `n \| bản cũ (ms) \| bản mới (ms)` | — |
| 5. Thoát | `5` (str) | `Đã chốt ca. Tạm biệt!` | Sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Phân tích report_slow

| Dòng lệnh | Số node đi qua hoặc phần tử bị chép mỗi lần | Tổng theo n | Lý do |
|---|---|---|---|
| `log.count()` | `n` | `n` | Duyệt cả danh sách để đếm |
| `log.get(i)` | `i` | O(n²) | Mỗi vòng lặp đi lại từ `head` |
| `totals = ...` | 3 | `3n` = O(n) | Tạo tuple mới mỗi lần cộng |
| `over = over + [code]` | Độ dài `over` | O(n²) | Tạo list mới và chép lại phần tử cũ |

Big-O thời gian, bộ nhớ phụ: Thời gian **O(n²)**, bộ nhớ phụ **O(k)** (`k <= n`).

## 3. Thiết kế report_fast và số đo

Duyệt một lượt bằng `current = log.head`, dùng 3 biến tổng, cập nhật `largest` và `over.append(code)`. Độ phức tạp: thời gian **O(n)**, bộ nhớ phụ **O(k)**.

Phiên bản Python, máy đo: Python 3.14.5, Windows.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 1.46 | 0.04 |
| 1.000 | 6.71 | 0.08 |
| 2.000 | 28.20 | 0.33 |

## Nghiên cứu mở rộng

Node thường lưu thuộc tính ở đâu: Trong `__dict__` của từng đối tượng.

`__slots__` thay đổi gì, đánh đổi: Bỏ `__dict__`, lưu theo slot cố định giúp giảm RAM và truy cập nhanh hơn; đổi lại không thêm được thuộc tính động.

Nguồn đã đọc:

1. https://docs.python.org/3/reference/datamodel.html#slots
2. https://docs.python.org/3/library/timeit.html
