# Phân tích lỗi: chọn cách xếp

## 1. Chạy tay count_out_of_order

Chạy trên `[75, 99, 99, 129, 149]` (`len = 5`):

| k | Cặp | Kết quả so sánh (`>=`) |
|---|---|---|
| 0 | `(75, 99)` | `75 >= 99` -> `False` (`count = 0`) |
| 1 | `(99, 99)` | `99 >= 99` -> `True` (`count = 1`) |
| 2 | `(99, 129)` | `99 >= 129` -> `False` (`count = 1`) |
| 3 | `(129, 149)` | `129 >= 149` -> `False` (`count = 1`) |
| 4 | `(149, ?)` | Lỗi `IndexError: list index out of range` vì `k + 1 = 5` |

Lỗi xảy ra ở `k = 4`.

## 2. Lỗi với giá bằng nhau

Nếu chỉ sửa `range(len(prices) - 1)`, `[75, 99, 99, 129, 149]` đếm được **1 cặp lệch** (tại `99 >= 99`) và nhận gợi ý sai là `"Gần xếp xong: Insertion sort"`. Nguyên nhân do dòng `if prices[k] >= prices[k + 1]:` dùng `>=` thay vì `>`.

## 3. Lỗi với list một phần tử

Với `[120]`: `bad = 0`, `len(prices) - 1 = 0`. Vì `choose_algorithm` kiểm tra `if bad == len(prices) - 1:` trước `if bad == 0:`, nên `0 == 0` đúng ngay và trả về `"Xếp ngược: đảo list"`. Cách sửa: đổi thứ tự đưa `if bad == 0:` lên trước `if bad == len(prices) - 1:`.

## 4. Danh sách lỗi và dữ liệu làm lộ

Có **3 lỗi**:

| Lỗi | Dòng | Dữ liệu làm lộ |
|---|---|---|
| Vượt chỉ số cuối (`len(prices)` thay vì `len(prices) - 1`) | `for k in range(len(prices)):` | `[1]` |
| Đếm nhầm giá bằng nhau | `if prices[k] >= prices[k + 1]:` | `[5, 5]` |
| Thứ tự xét `bad == len(prices) - 1` trước `bad == 0` | `if bad == len(prices) - 1:` | `[120]` |

## 5. List xếp ngược

List xếp ngược có `n` phần tử (giá giảm nghiêm ngặt) có **`n - 1` cặp lệch**. Chỉ cần đảo list (`O(n)` hoán đổi, không tốn phép so sánh), trong khi Bubble sort với `n = 1.000` tốn `1000 * 999 / 2 = 499.500` phép so sánh.

## 6. Chi phí đo trước

`count_out_of_order` tốn **`n - 1` phép so sánh** (`O(n)`). So với Insertion sort trên list gần xếp xong cũng chỉ tốn cỡ `n` phép so sánh (hoặc `sorted()` tốn `O(n log n)`), việc đo trước chi phí `O(n)` là rất đáng vì giúp tránh được `O(n^2)` khi list xáo trộn hoặc xếp ngược.

## 7. Một cặp lệch mà vẫn tốn nhiều

List `[10, 20, 30, 40, 50, 5]` (`n = 6`, phần tử nhỏ nhất đứng cuối) có đúng **1 cặp lệch** (`50 > 5`), nhưng Insertion sort vẫn tốn **9 phép so sánh** (4 lần đầu mỗi phần tử 1 phép, phần tử cuối `5` phải so sánh lùi cả 5 phần tử đứng trước).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` | `0 \| Đã xếp: không cần xếp` | `0 \| Đã xếp: không cần xếp` |
| `[120]` | `0 \| Đã xếp: không cần xếp` | `0 \| Đã xếp: không cần xếp` |
| `[20, 20]` | `0 \| Đã xếp: không cần xếp` | `0 \| Đã xếp: không cần xếp` |
| `[20, 10]` | `1 \| Xếp ngược: đảo list` | `1 \| Xếp ngược: đảo list` |
| `[75, 99, 99, 129, 149]` | `0 \| Đã xếp: không cần xếp` | `0 \| Đã xếp: không cần xếp` |
| `[259, 99, 389, 149, 459, 129]` | `3 \| Xáo trộn: sorted()` | `3 \| Xáo trộn: sorted()` |
