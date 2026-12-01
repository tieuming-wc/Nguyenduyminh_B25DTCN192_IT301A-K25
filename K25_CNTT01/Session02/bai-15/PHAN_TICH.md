# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 2 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `['KH01', 'KH03']` | `[]` | Sai | `['KH01', 'KH03']` / `['KH01', 'KH03']` |
| 3 | `(["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2)` | `['KH02', 'KH09']` | `['KH09', 'KH02']` | Sai | `['KH02', 'KH09']` / `['KH02', 'KH09']` |
| 4 | `([" kh02 ", "KH02", "kh02"], 2)` | `['KH02']` | `[]` | Sai | `['KH02']` / `['KH02']` |
| 5 | `(["KH01", "KH02", "KH01", "KH03", "KH01"], 2)` | `['KH01']` | `['KH01']` | Đúng | `['KH01']` / `['KH01']` |
| 6 | `([], 2)` | `[]` | `[]` | Đúng | `[]` / `[]` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `if buyers.count(b) > min_orders ...` | Dùng `>` thay vì `>=`, bỏ sót khách có đúng `min_orders` đơn |
| 2 | `([" kh02 ", "KH02", "kh02"], 2)` | `for b in buyers:` (thiếu chuẩn hóa) | Không `.strip().upper()` nên `" kh02 "`, `"KH02"`, `"kh02"` bị tính là 3 khách khác nhau |
| 3 | `(["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2)` | `return result` (thiếu sắp xếp) | Giữ nguyên thứ tự xuất hiện thay vì xếp tăng dần theo mã |

### Chạy tay lỗi 1

- Dữ liệu: `buyers = ["KH01", "KH01"]`, `min_orders = 2`.
- Lần 1 (`b = "KH01"`): `buyers.count("KH01") = 2`, điều kiện `2 > 2` là `False` -> không thêm.
- Lần 2 (`b = "KH01"`): `2 > 2` là `False` -> trả về `[]` (sai, đúng là `["KH01"]`).

### Chạy tay lỗi 2

- Dữ liệu: `buyers = [" kh02 ", "KH02", "kh02"]`, `min_orders = 2`.
- Lần 1 (`b = " kh02 "`): `count = 1 < 2`.
- Lần 2 (`b = "KH02"`): `count = 1 < 2`.
- Lần 3 (`b = "kh02"`): `count = 1 < 2` -> trả về `[]` (sai, đúng là `["KH02"]`).

### Chạy tay lỗi 3

- Dữ liệu: `buyers = ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"]`, `min_orders = 2`.
- `b = "KH09"`: `count = 3 > 2`, `result = ["KH09"]`.
- `b = "KH02"`: `count = 3 > 2`, `result = ["KH09", "KH02"]` -> trả về `["KH09", "KH02"]` (sai thứ tự, đúng là `["KH02", "KH09"]`).

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: `n * n = n²` lần (mỗi lần gọi `count()` duyệt cả `n` phần tử).

Số lần so sánh của `in result`: Nếu mọi khách đều đủ ngưỡng (ví dụ `min_orders = 1`), `result` tăng dần tới `n` phần tử nên tổng số so sánh là `0 + 1 + ... + (n - 1) = n(n - 1) / 2` = O(n²).

Big-O thời gian: **O(n²)** ; bộ nhớ phụ: **O(k)** (với `k <= n` là số khách đủ điều kiện trong `result`).

Thời gian đo với 50.000 đơn: **19.082 giây** (Python 3.14.5, Windows).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Chuẩn hóa trước vào list mới `normalized = [b.strip().upper() for b in buyers]` để không sửa `buyers` |
| `buyers.count(b) > min_orders` | Sửa | Đổi thành `normalized.count(b) >= min_orders` để tính cả trường hợp bằng `min_orders` |
| `b not in result` và `append` | Giữ | Tránh trùng lặp mã khách trong `result` |
| Giá trị trả về `result` | Sửa | Thêm `result.sort()` trước khi `return` để xếp tăng dần theo mã |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai sự thật: thực tế tốn O(n²) thời gian và O(k) bộ nhớ phụ |

## 5. Giải pháp thứ hai

Ý tưởng: Chuẩn hóa và sắp xếp bản sao tăng dần (`sorted()`), sau đó duyệt 1 lượt đếm các mã giống nhau đứng cạnh nhau.

Mã giả:

```text
nếu buyers rỗng: trả về []
sorted_buyers = sorted(b.strip().upper() cho b in buyers)
current = sorted_buyers[0], count = 1, result = []
duyệt từ phần tử thứ 2:
    nếu bằng current: count += 1
    ngược lại: nếu count >= min_orders thì thêm current vào result; đặt lại current, count = 1
kiểm tra nhóm cuối: nếu count >= min_orders thì thêm current vào result
trả về result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | ~19.08 giây | 0.005 giây |
| Dễ đọc | Dễ đọc | Khá dễ đọc |
| Phù hợp với 100 đơn / 50.000 đơn | Ổn với 100 đơn; quá chậm với 50.000 đơn | Tốt cho cả 100 đơn và 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: Chọn **giải pháp thứ hai (`loyal_customers_fast`)** vì nhanh hơn hàng nghìn lần ở 50.000 đơn (0.005s so với 19.08s), vẫn đảm bảo đúng mọi quy tắc nghiệp vụ và không dùng `set`/`dict`.
