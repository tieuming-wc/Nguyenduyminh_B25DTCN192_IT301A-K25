# Phân tích và thiết kế: phân trang kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `page_count` | `total`: `int`, `size`: `int` | `int` (số trang cần hiển thị) | `total == 0` -> `0`; trang cuối thiếu -> vẫn tính 1 trang |
| `get_page` | `trips`: `list[tuple]`, `criterion`: `str`, `page`: `int`, `size`: `int` | `list[str]` các dòng của trang `page` (STT toàn bảng) | `size` ngoài `1..50`: `["Kích thước trang phải từ 1 đến 50"]`; tiêu chí sai: `["Tiêu chí không hợp lệ: <tên>"]`; `trips == []`: `["Không có chuyến"]`; `page` ngoài `1..total_pages`: `["Trang <p> không tồn tại (có <t> trang)"]` |

## 2. Công thức số trang và vị trí

- Số trang không dùng số thực: `total_pages = (total + size - 1) // size`.
- Vị trí đầu (0-based): `start = (page - 1) * size`.
- Vị trí cuối (exclusive): `end = min(start + size, total)` (hoặc cắt lát `ranked[start:start + size]`).
- Kiểm tra với `size = 3`:
  - `0` chuyến -> `(0 + 2) // 3 = 0` trang.
  - `1` chuyến -> `(1 + 2) // 3 = 1` trang.
  - `3` chuyến -> `(3 + 2) // 3 = 1` trang.
  - `4` chuyến -> `(4 + 2) // 3 = 2` trang.
  - `7` chuyến -> `(7 + 2) // 3 = 3` trang (trang 3: `start = 6`, chỉ còn 1 dòng STT `7.`).

## 3. Giải thuật get_page và lưu đồ

- **B1**: Nếu `size < 1` hoặc `size > 50` -> trả `["Kích thước trang phải từ 1 đến 50"]`.
- **B2**: Chuẩn hóa `crit = normalize(criterion)`; nếu `crit not in KEYS` -> trả `[f"Tiêu chí không hợp lệ: {criterion.strip()}"]`.
- **B3**: Nếu `trips` rỗng -> trả `["Không có chuyến"]`.
- **B4**: Tính `total_pages = page_count(len(trips), size)`; nếu `page < 1` hoặc `page > total_pages` -> trả `[f"Trang {page} không tồn tại (có {total_pages} trang)"]`.
- **B5**: Tạo bản sao đã xếp ổn định `ranked = sorted(trips, key=KEYS[crit])`.
- **B6**: Cắt `ranked[start:start + size]` với `start = (page - 1) * size`, định dạng từng dòng kèm STT `start + offset + 1`.

```text
[Kiểm tra size 1..50] --Sai--> [Lỗi size]
         | Đúng
[Kiểm tra criterion] --Sai--> [Lỗi tiêu chí]
         | Đúng
[Kiểm tra trips rỗng] --Đúng--> [Không có chuyến]
         | Không
[Kiểm tra page 1..total_pages] --Sai--> [Trang không tồn tại]
         | Đúng
[sorted(trips, key=KEYS[crit])] -> [Cắt lát trang & định dạng]
```

## 4. Vì sao cần cách xếp ổn định

- Khi người dùng bấm sang trang mới, `get_page` gọi lại thuật toán sắp xếp trên toàn bộ `trips`. Nếu thuật toán **không ổn định**, các chuyến có khóa bằng nhau có thể đổi thứ tự giữa hai lần gọi.
- **Ví dụ** (3 chuyến cùng giá 250k: `A, B, C`, mỗi trang 2 chuyến):
  - Lần gọi trang 1 ra `[A, B, C]` -> trang 1 hiện `A, B`.
  - Lần gọi trang 2 nếu đổi thứ tự thành `[C, B, A]` -> trang 2 chỉ hiện `A`! Kết quả: `A` xuất hiện ở **cả hai trang**, còn `C` **biến mất**.
- `sorted()` của Python (Timsort) **ổn định**, luôn giữ thứ tự mở bán gốc cho các chuyến cùng giá nên không bao giờ xảy ra lỗi này.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `(TRIPS, "giá tăng", 3, 3)` | `["7. FT102 07:00 310 nghìn, 20 ghế"]` | `["7. FT102 07:00 310 nghìn, 20 ghế"]` |
| `(TRIPS, " Nhiều ghế trống ", 1, 4)` | `FT102, FT101, FT108, FT110` | Khớp |
| `(TRIPS, "giá tăng", 0, 3)` | `["Trang 0 không tồn tại (có 3 trang)"]` | Khớp |
| `([], "rẻ", 1, 5)` | `["Tiêu chí không hợp lệ: rẻ"]` | Khớp |
| `([], "giờ sớm", 2, 51)` | `["Kích thước trang phải từ 1 đến 50"]` | Khớp |
| `([], "giờ sớm", 2, 5)` | `["Không có chuyến"]` | Khớp |

## 6. Độ phức tạp

- **Một lần gọi `get_page`**: Thời gian **O(n log n + s)** (với `n` chuyến và kích thước trang `s`, chi phí chính là `sorted` mất `O(n log n)` và định dạng `s` dòng), bộ nhớ phụ **O(n)** (bản sao `ranked`).
- **Đọc liền `p` trang**: Tổng chi phí **O(p × n log n)** vì mỗi trang đều sắp xếp lại toàn bộ `n` chuyến.
- **Cách giảm**: Sắp xếp `trips` **một lần** (hoặc cache kết quả `sorted` theo tiêu chí), các lần chuyển trang sau chỉ cần cắt lát **O(s)**.
