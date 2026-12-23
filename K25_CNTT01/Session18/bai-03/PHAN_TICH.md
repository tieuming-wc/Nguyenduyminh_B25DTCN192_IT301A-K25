# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | `1`, chọn `1`/`2` (str) | Danh sách `<mã> \| <giờ> \| <phim> \| <ghế/Hết vé>`, `(xếp xong sau <k> lượt)` | Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`; không sửa lịch gốc |
| 2. Thêm suất | `2`, mã, phim, giờ, ghế (str) | `Đã thêm suất <MÃ>` | Trùng/trống mã: `Lỗi: Mã suất trống hoặc đã có: <MÃ>`; tên trống: `Lỗi: Tên phim không được để trống`; giờ sai: `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`; ghế sai: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | `3`, mã, số vé (str) | `Đặt vé thành công. Còn <k> ghế` | Mã không có: `Lỗi: Không có suất <MÃ>`; vé sai (`0`, `11`, chữ): `Lỗi: Số vé phải từ 1 đến 10`; thiếu ghế: `Lỗi: Suất <MÃ> chỉ còn <k> ghế` |
| 4. Thoát | `4` (str) | `Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()`.
2. Lặp vô hạn: in menu chính `1–4`, đọc `choice`.
3. Chọn `1`: in menu phụ `1–2`; sai in thông báo lỗi và quay lại menu chính; đúng gọi `sort_shows(shows, mode)` rồi in danh sách và số lượt.
4. Chọn `2` hoặc `3`: nhập tham số, gọi `add_show`/`book` trong `try/except ValueError`, nếu lỗi in `Lỗi: <thông báo>`.
5. Chọn `4`: in `Tạm biệt!` và thoát.

## 3. Hàm so sánh cho hai cách xếp

Hàm `_comes_before(a, b, mode)` kiểm tra suất `a` có đứng trước suất `b` không:
- `mode == "gio"` (giờ tăng dần, cùng giờ theo mã): `(a[2], a[0]) < (b[2], b[0])`.
- `mode == "ghe"` (ghế giảm dần, cùng ghế theo mã): `(-a[3], a[0]) < (-b[3], b[0])`.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

**Giải thuật**:
1. Sao chép `rows = [s[:] for s in shows]`, `passes = 0`.
2. Lặp `i` từ `0` đến `n - 2`: tăng `passes`, đặt `swapped = False`.
3. Duyệt `j` từ `0` đến `n - 2 - i`: nếu `_comes_before(rows[j + 1], rows[j], mode)` thì đổi chỗ `rows[j], rows[j + 1]` và đặt `swapped = True`.
4. Nếu `not swapped`: thoát vòng lặp sớm. Trả về `(rows, passes)`.

**Lưu đồ**:
```text
[Bắt đầu] -> [rows = bản sao shows, passes = 0] -> [i = 0..n-2]
   -> [passes += 1, swapped = False] -> [j = 0..n-2-i]
   -> (rows[j+1] đứng trước rows[j]?) --Đúng--> [Đổi chỗ, swapped = True]
                                      --Sai---> [Tiếp j]
   -> (Hết j: swapped == False?) --Đúng--> [Dừng sớm] -> [Trả (rows, passes)]
                                 --Sai---> [Tăng i]
```

**Chạy tay xếp theo giờ trên 5 suất mẫu** (`[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`):
- **Lượt 1** (`i = 0`): đổi `(S1,S2)`, `(S1,S3)`, `(S1,S4)` -> `[S2, S3, S4, S1, S5]`, `swapped = True`.
- **Lượt 2** (`i = 1`): đổi `(S3,S4)` -> `[S2, S4, S3, S1, S5]`, `swapped = True`.
- **Lượt 3** (`i = 2`): kiểm tra `(S2,S4)`, `(S4,S3)` không có đổi chỗ -> `swapped = False`, **dừng sau 3 lượt**.

*Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy?* Vì thuật toán chỉ biết danh sách đã có thứ tự sau khi duyệt trọn một lượt mà không phát hiện cặp nghịch thế nào (`swapped == False`).
