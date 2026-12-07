# Phân tích lỗi: chèn điểm dừng vào lộ trình

## 1. Chạy tay chèn "Chợ Lớn" (mã hiện tại)

Trước khi chèn: `_data = ["Đón khách", "Bến Thành", "Sân bay", None]`, `_size = 3`, `_capacity = 4`, `moves = 0`.

| Vòng (j) | Lệnh gán | _data sau vòng |
|---|---|---|
| j = 1 | `_data[2] = _data[1]` = "Bến Thành" | `["Đón khách", "Bến Thành", "Bến Thành", None]` |
| j = 2 | `_data[3] = _data[2]` = "Bến Thành" | `["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"]` |

Sau vòng: `_data[1] = "Chợ Lớn"` → `["Đón khách", "Chợ Lớn", "Bến Thành", "Bến Thành"]`, `_size = 4`, `moves = 2`.

**Vòng làm mất "Sân bay": vòng `j = 1`.** Lệnh `_data[2] = _data[1]` ghi đè "Sân bay" (tại ô 2) bằng "Bến Thành" trước khi "Sân bay" có được dời sang ô 3. Vì dịch theo chiều trước-sau, mỗi bước đều ghi đè phần tử chưa kịp dịch.

## 2. Vòng dịch đúng chiều; chạy tay lại

Vòng đúng: `for j in range(self._size, index, -1)` với `index = 1`, `self._size = 3` → `j = 3, 2`.

| Vòng (j) | Lệnh gán | _data sau vòng | moves |
|---|---|---|---|
| j = 3 | `_data[3] = _data[2]` = "Sân bay" | `["Đón khách", "Bến Thành", "Sân bay", "Sân bay"]` | 1 |
| j = 2 | `_data[2] = _data[1]` = "Bến Thành" | `["Đón khách", "Bến Thành", "Bến Thành", "Sân bay"]` | 2 |

Sau vòng: `_data[1] = "Chợ Lớn"` → `["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]`, `_size = 4`.

Kết quả: `['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Sân bay'] | dịch: 2` ✓ (không mất điểm nào).

## 3. Vì sao lần chèn thứ hai báo `IndexError`

Sau lần chèn đầu (mã lỗi): `_size = 4`, `_capacity = 4` → vùng lưu đã **đầy**.

Lần chèn `insert(-1, "Quận 3")` của mã hiện tại:
- Không chuẩn hóa chỉ số âm, nên `index` vẫn là `-1`.
- Vòng `for j in range(-1, 4)` chạy `j = -1, 0, 1, 2, 3`.
- Khi `j = 3`: lệnh `self._data[4] = self._data[3]` truy cập chỉ số `4`, vượt quá `_capacity - 1 = 3` → `IndexError: list assignment index out of range`.

Nguyên nhân cốt lớp: (1) vòng dịch sai chiều đã làm hỏng dữ liệu, (2) không kiểm tra `_size == _capacity` và gọi `_resize` trước khi ghi vào ô `_size`.

## 4. Chỉ số âm

Mã hiện tại: `index = -1` không được xử lý (giữ nguyên `-1`), dẫn đến sai logic như mục 3.

Theo đặc tả:
- `index = -1` tính từ cuối → chỉ số `size + (-1) = size - 1` (chèn **trước** điểm cuối). Với `size = 4` → `index = 3`.
- `index = -99`: `size + (-99) < 0` → nhỏ hơn `-len` → chèn đầu (`index = 0`).

## 5. Số tham chiếu phải dịch; Big-O

Lộ trình 6 điểm (`size = 6`). Số tham chiếu dịch = `size - index`.

| Chèn vào | Số tham chiếu dịch |
|---|---|
| 0 | 6 |
| 2 | 4 |
| len (6) | 0 |

Big-O của `insert`:
- Trường hợp xấu nhất (chèn đầu, `index = 0`): phải dịch `n` tham chiếu → **O(n)**.
- Trường hợp tốt nhất (chèn cuối, `index = len`): không dịch tham chiếu → **O(1)**.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Lộ trình rỗng, `insert(0, "A")` | `["A"]`, `len == 1` | Đúng |
| Chèn khi đầy (`size == capacity`), `insert(0, "X")` | Mở rộng gấp đôi, không `IndexError`, các phần tử cũ giữ nguyên thứ tự | Đúng |
| Chỉ số âm, `insert(-1, "X")` trên `["A","B","C"]` | `["A","B","X","C"]` | Đúng |
| Chỉ số vượt, `insert(99, "Z")` trên `["A","B","C"]` | `["A","B","C","Z"]` (chèn cuối) | Đúng |
