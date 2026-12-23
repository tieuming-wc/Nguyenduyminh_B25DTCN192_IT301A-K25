# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem theo giá | `1`, thuật toán `1`–`3` (str) | Danh sách `<mã> \| <tên> \| <giá> nghìn`, `Số phép so sánh: <k>` | Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`; cùng giá giữ mã nhỏ trước; không sửa danh sách gốc |
| 2. Thêm sản phẩm | `2`, mã, tên, giá (str) | `Đã thêm <MÃ>` | Mã sai: `Lỗi: Mã phải có dạng DMX và 3 chữ số`; trùng: `Lỗi: Mã đã có: <MÃ>`; tên trống: `Lỗi: Tên sản phẩm không được để trống`; giá sai: `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian | `3` (str) | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)` | Dựng dữ liệu ngoài phần tính giờ; xếp bản chép |
| 4. Thoát | `4` (str) | `Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `products = make_products()`.
2. Lặp vô hạn: in menu chính `1–4`, đọc lựa chọn.
3. Chọn `1`: in menu phụ `1–3`; sai báo lỗi, đúng gọi `sort_products(products, alg)` và in danh sách + số phép so sánh.
4. Chọn `2`: nhập mã, tên, giá, gọi `add_product` trong `try/except ValueError`.
5. Chọn `3`: gọi `bench((500, 1000, 2000))` và in bảng kết quả.
6. Chọn `4`: in `Tạm biệt!` và thoát.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu mẫu: `[DMX104(1290), DMX101(690), DMX107(890), DMX102(690), DMX110(2190)]`.

- **Selection sort**: tìm min lần lượt cho 4 vị trí đầu -> `4 + 3 + 2 + 1` = **10 phép so sánh**.
- **Bubble sort có cờ**:
  - Lượt 1: 4 lần so sánh (`[101, 104, 102, 107, 110]`, `swapped=True`).
  - Lượt 2: 3 lần so sánh (`[101, 102, 104, 107, 110]`, `swapped=True`).
  - Lượt 3: 2 lần so sánh (`swapped=False`, dừng). Tổng: `4 + 3 + 2` = **9 phép so sánh**.
- **Insertion sort**:
  - `i=1` (`101`): 1 lần so sánh (`101 < 104`).
  - `i=2` (`107`): 2 lần so sánh (`107 < 104`, `107 > 101`).
  - `i=3` (`102`): 3 lần so sánh (`102 < 104`, `102 < 107`, `102 > 101`).
  - `i=4` (`110`): 1 lần so sánh (`110 > 104`). Tổng: `1 + 2 + 3 + 1` = **7 phép so sánh**.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 52.8 | 58.0 | 28.4 |
| 1.000 | 215.2 | 299.0 | 194.4 |
| 2.000 | 1033.5 | 968.6 | 511.1 |

Phiên bản Python, máy đo: Python 3.14.5, Windows.

## 5. Nhận xét

- Khi `n` tăng gấp đôi, thời gian cả ba thuật toán tăng khoảng **3.2 – 5.2 lần** (xấp xỉ 4 lần, khớp với độ phức tạp $O(n^2)$).
- Số phép so sánh là thước đo tốt hơn thời gian vì không phụ thuộc phần cứng, hệ điều hành hay tiến trình nền, giúp so sánh công bằng thuật toán trên cùng đầu vào.
