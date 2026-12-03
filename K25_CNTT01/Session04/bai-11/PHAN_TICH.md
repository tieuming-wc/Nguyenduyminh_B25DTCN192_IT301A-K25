# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm             | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                               | Trả về trong các bẫy                                 |
| --------------- | ---------------------- | ----------------------------------------------- | ---------------------------------------------------- |
| `digits_value`  | `digits`: `str`        | `int` (`"2024"` -> `2024`, `"007"` -> `7`)      | Rỗng hoặc có ký tự ngoài `0-9`: `None`               |
| `parse_amount`  | `text`: `str`          | `int` (`" 20.000 đ "` -> `20000`, `"0"` -> `0`) | Nhóm dấu chấm sai, ký tự lạ, rỗng, chỉ `"đ"`: `None` |
| `total_amounts` | `texts`: `list[str]`   | `(tổng_hợp_lệ, số_dòng_lỗi)`                    | Dòng lỗi cộng `1` vào bộ đếm lỗi; `[]` -> `(0, 0)`   |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi       | digits_value                                                                       | total_amounts                                                       |
| ------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Cơ sở         | `digits == ""` trả về `None`; `len(digits) == 1` trả về giá trị chữ số hoặc `None` | `texts == []` trả về `(0, 0)`                                       |
| Phần ghép     | `digits_value(digits[:-1]) * 10 + chữ_số_cuối` (trả `None` nếu có `None`)          | Cộng phần tử đầu vào `rest_total` hoặc tăng `rest_invalid` thêm `1` |
| Tiến về cơ sở | Mỗi lần gọi cắt bớt 1 ký tự (`digits[:-1]`), độ dài giảm 1                         | Mỗi lần gọi bỏ phần tử đầu (`texts[1:]`), độ dài giảm 1             |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào

- Đi xuống: `"305"` -> `"30"` -> `"3"` (cơ sở: `3`).
- Quay lên: `"30"` nhận `3 * 10 + 0 = 30`; `"305"` nhận `30 * 10 + 5 = 305`.
- Khi một tầng gặp ký tự lạ, nó trả về `None`; tầng trên kiểm tra `if prefix is None: return None` nên `None` truyền thẳng lên tầng đầu mà không tính tiếp.

## 4. Các bước của parse_amount

1. Bỏ khoảng trắng hai đầu (`strip()`).
2. Bỏ chữ `đ` ở cuối (nếu có) và khoảng trắng trước nó.
3. Kiểm tra rỗng (nếu rỗng trả `None`).
4. Nếu có `.`: tách nhóm, kiểm tra nhóm đầu dài 1–3, các nhóm sau dài đúng 3.
5. Gọi `digits_value` đọc phần chữ số.

Phải bỏ khoảng trắng và `đ` **trước** khi kiểm tra nhóm để tránh tính nhầm `đ`/khoảng trắng vào độ dài nhóm cuối, và kiểm tra nhóm **trước** `digits_value` để phát hiện lỗi dấu chấm (như `1.23.456`).

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

- Bỏ chữ số cuối: chỉ cần `prefix * 10 + last`, không cần biết độ dài chuỗi còn lại.
- Bỏ chữ số đầu: cần biết **độ dài** phần còn lại (tính `first * 10**(len - 1) + rest`), phức tạp hơn.

## 6. Bộ dữ liệu thử và độ phức tạp

| Đầu vào        | Mong đợi | Thực tế |
| -------------- | -------- | ------- |
| `" 20.000 đ "` | `20000`  | `20000` |
| `"đ"`          | `None`   | `None`  |
| `"1.23.456"`   | `None`   | `None`  |
| `".500"`       | `None`   | `None`  |
| `"12a"`        | `None`   | `None`  |
| `"0"`          | `0`      | `0`     |

- `digits_value`: Thời gian **O(d)** (hoặc O(d²) nếu tính chi phí cắt chuỗi `[:-1]` mỗi tầng), bộ nhớ phụ **O(d)** cho stack đệ quy.
- `total_amounts`: Thời gian **O(n × d)** (hoặc O(n² + n × d) do `texts[1:]`), bộ nhớ phụ **O(n + d)**.
