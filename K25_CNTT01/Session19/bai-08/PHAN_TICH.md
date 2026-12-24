# Phân tích lỗi: kiểm tra bảng xếp hạng chuyến

## 1. Chạy tay mã hiện tại

| Bảng | k | Cặp được so | Kết quả |
|---|---|---|---|
| Máy chủ A (`dung`) | 0 | `("05:30", 250, "FT101")` vs `("09:15", 250, "FT103")` | `250 >= 250` đúng -> trả `"Sai ở vị trí 1: FT101 đứng trước FT103"` |
| Tuyến một chuyến | 0 | `ranking[0]` vs `ranking[1]` | `IndexError: list index out of range` vì chỉ có 1 phần tử |

## 2. Lỗi báo sai bảng đúng

- Dòng `if a[1] >= b[1]:` làm bảng đúng của máy chủ A bị báo sai.
- Quy tắc bị hiểu sai: hai chuyến **cùng giá** (`a[1] == b[1]`) là hợp lệ nếu giờ không muộn hơn (hoặc bằng cả giá và giờ), không phải là vi phạm.

## 3. Lỗi IndexError

- Dòng `a, b = ranking[k], ranking[k + 1]` gây `IndexError` vì vòng `for k in range(len(ranking)):` chạy tới `k = len(ranking) - 1`, làm `k + 1 == len(ranking)` vượt chỉ số cuối.
- Với máy chủ B, C hàm không báo lỗi Python vì đều có cặp vi phạm ở đầu/giữa (`k = 0` hoặc `k = 1`) nên `return` thoát sớm trước khi `k` chạm cuối bảng.

## 4. Điều kiện còn thiếu

- Sau khi chỉ đổi `>=` thành `>`, máy chủ B **không còn** bị phát hiện nữa (`250 > 250` là `False`), trả nhầm `"Đúng thứ tự"`.
- Điều kiện còn thiếu: khi **cùng giá** (`a[1] == b[1]`), phải kiểm tra thêm tiêu chí phụ là giờ (`a[0] > b[0]`).

## 5. Điều kiện đúng hai cách

- **Cách 1 (so sánh tuple)**: `if (a[1], a[0]) > (b[1], b[0]):`
- **Cách 2 (`if` lồng nhau)**:
  ```python
  if a[1] > b[1] or (a[1] == b[1] and a[0] > b[0]):
  ```
- Chạy tay trên máy chủ B (`a = ("09:15", 250, "FT103")`, `b = ("05:30", 250, "FT101")`, `k = 0`):
  - Cách 1: `(250, "09:15") > (250, "05:30")` -> `True` -> trả `"Sai ở vị trí 1: FT103 đứng trước FT101"`.
  - Cách 2: `250 > 250` (`False`) `or` (`250 == 250` và `"09:15" > "05:30"`) (`True`) -> `True` -> trả `"Sai ở vị trí 1: FT103 đứng trước FT101"`.

## 6. Lỗi và loại bảng bị ảnh hưởng

- Lỗi `>=` (thay vì `>`): ảnh hưởng **bảng đúng** có chuyến cùng giá (báo sai oan) và **bảng sai giờ** (bắt nhầm lý do).
- Lỗi thiếu tiêu chí phụ giờ `a[0] > b[0]`: ảnh hưởng **bảng sai giờ** (bỏ lọt).
- Lỗi vòng lặp `range(len(ranking))`: ảnh hưởng **bảng đúng** và **bảng một chuyến** (gây `IndexError`; bảng rỗng không lặp nên không lỗi).

## 7. Độ phức tạp, so với xếp lại

- Số phép so sánh cặp nhiều nhất với bảng `n` chuyến: **`n - 1`** phép so sánh -> độ phức tạp thời gian **O(n)**, bộ nhớ phụ **O(1)**.
- So với cách xếp lại bằng `sorted` rồi so hai list: `sorted` tốn thời gian **O(n log n)** và bộ nhớ phụ **O(n)** để tạo list mới; cách duyệt 1 lượt nhanh hơn và tiết kiệm bộ nhớ hơn.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (bảng rỗng) | `Đúng thứ tự` | `Đúng thứ tự` |
| `[("07:00", 310, "FT102"), ("07:00", 310, "FT112")]` (trùng cả giá và giờ) | `Đúng thứ tự` | `Đúng thứ tự` |
| `[("05:30", 250, "FT101"), ("06:30", 275, "FT102"), ("06:00", 275, "FT103")]` (sai cuối) | `Sai ở vị trí 2: FT102 đứng trước FT103` | `Sai ở vị trí 2: FT102 đứng trước FT103` |
| `[("09:15", 250, "FT103"), ("05:30", 250, "FT101"), ("10:00", 275, "FT110")]` (sai đầu) | `Sai ở vị trí 1: FT103 đứng trước FT101` | `Sai ở vị trí 1: FT103 đứng trước FT101` |
