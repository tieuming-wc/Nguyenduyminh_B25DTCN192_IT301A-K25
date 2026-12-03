# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm                     | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                        | Trả về trong các bẫy                                                                                                    |
| ----------------------- | ---------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `choose_count_v1(n, k)` | `n, k`: `int`          | `int` (số cách chọn `k` trong `n`)       | `k = 0` hoặc `k = n`: `1`; `k < 0` hoặc `k > n`: `0`                                                                    |
| `choose_count_v2(n, k)` | `n, k`: `int`          | `int` (cùng kết quả với `v1`)            | `k = 0` hoặc `k = n`: `1`; `k < 0` hoặc `k > n`: `0`                                                                    |
| `prize_message(n, k)`   | `n, k`: `int`          | `"Có <số> cách chọn <k> ô trong <n> ô."` | `n <= 0` hoặc `k <= 0`: `"Dữ liệu trò chơi không hợp lệ."`; `k > n`: `"Không đủ ô: cần chọn <k> ô nhưng chỉ có <n> ô."` |

## 2. Giải pháp 1 (`choose_count_v1` — Đệ quy thuần)

Ý tưởng: Xét hộp thứ `n`: hoặc chọn nó (`C(n - 1, k - 1)`), hoặc bỏ qua (`C(n - 1, k)`), rồi cộng hai nhánh bằng đệ quy thuần không lưu kết quả.

Minh họa trên ví dụ ở mục 1: `C(5, 2) = C(4, 1) + C(4, 2) = 4 + 6 = 10`.

Mã giả:

```text
nếu k < 0 hoặc k > n: trả về 0
nếu k == 0 hoặc k == n: trả về 1
trả về v1(n - 1, k - 1) + v1(n - 1, k)
```

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:

- Cơ sở: `k < 0` hoặc `k > n` trả `0`; `k == 0` hoặc `k == n` trả `1`.
- Phần ghép: `v1(n - 1, k - 1) + v1(n - 1, k)`.
- Tiến về cơ sở: mỗi lần gọi giảm `n` đi `1`, tiến dần về `k == 0` hoặc `k == n`.
- Độ sâu call stack lớn nhất: **n** (tại `n = 40` có thể tới `40`, nhưng thời gian bùng nổ $O(2^n)$).

## 3. Giải pháp 2 (`choose_count_v2` — Đệ quy có nhớ với `@lru_cache`)

Ý tưởng: Vẫn dùng công thức đệ quy `C(n, k) = C(n - 1, k - 1) + C(n - 1, k)`, nhưng gắn `@lru_cache(maxsize=None)` để mỗi cặp `(n, k)` chỉ tính đúng một lần rồi tái sử dụng.

Minh họa trên ví dụ ở mục 1: `C(5, 2)` tính `C(4, 1)` và `C(4, 2)`; khi `C(4, 2)` cần `C(3, 1)`, kết quả được lấy ngay từ cache.

Mã giả:

```text
@lru_cache(maxsize=None)
hàm v2(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    nếu k == 0 hoặc k == n: trả về 1
    trả về v2(n - 1, k - 1) + v2(n - 1, k)
```

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:

- Cơ sở, phần ghép, tiến về cơ sở giống Giải pháp 1.
- Độ sâu call stack lớn nhất: **n** (với `n = 300`, độ sâu tối đa `300 < 1000` nên không bị `RecursionError`).

## 4. Đo thời gian và số lời gọi

| Kích thước   | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 (hits+misses / misses) |
| ------------ | ------------------ | ------------------ | -------------- | ------------------------------------- |
| `n=16, k=8`  | 0.00498            | 0.000071           | 25.739         | 129 (80)                              |
| `n=18, k=9`  | 0.01904            | 0.000084           | 97.239         | 163 (99)                              |
| `n=20, k=10` | 0.08079            | 0.000100           | 369.511        | 201 (120)                             |
| `n=22, k=11` | 0.29421            | 0.000116           | 1.410.863      | 243 (143)                             |

Phiên bản Python và máy đo: Python 3.14.5, Windows.

## 5. So sánh

| Tiêu chí                             | Giải pháp 1                      | Giải pháp 2                                                     |
| ------------------------------------ | -------------------------------- | --------------------------------------------------------------- |
| Thời gian (Big-O)                    | O(2^n)                           | O(n × k)                                                        |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(n)                             | O(n × k)                                                        |
| Kết quả đo                           | Tăng hàm mũ (`0.294s` ở `n=22`)  | Gần như tức thì (`0.000116s` ở `n=22`)                          |
| Dễ đọc, dễ bảo trì                   | Rất dễ                           | Rất dễ (chỉ thêm `@lru_cache`)                                  |
| Phù hợp với bối cảnh                 | Không (đứng máy ở `n=40`, `300`) | Rất phù hợp (`300` chọn `150` dưới 2 giây, số nguyên chính xác) |

Giải pháp được chọn và lý do: Chọn **Giải pháp 2 (`choose_count_v2`)** cho `prize_message` vì đạt thời gian O(n × k), tính `300` chọn `150` dưới 2 giây không sai số thập phân và không gặp `RecursionError`.

## 6. Chạy tay (`n = 5, k = 2`)

| Bước | Giải pháp 1                                                | Giải pháp 2                                                                   |
| ---- | ---------------------------------------------------------- | ----------------------------------------------------------------------------- |
| 1    | `(5,2) -> (4,1) + (4,2)`                                   | `(5,2) -> (4,1) + (4,2)` (lưu cache `(5,2)`)                                  |
| 2    | `(4,1) -> (3,0) + (3,1)` -> `(2,0)+(2,1)` -> `(1,0)+(1,1)` | Tính `(4,1)` và lưu các trạng thái `(3,0), (3,1), (2,0), (2,1), (1,0), (1,1)` |
| 3    | `(4,2) -> (3,1) + (3,2)`: tính lại `(3,1)` từ đầu          | `(4,2) -> (3,1) + (3,2)`: `(3,1)` lấy từ cache (hit)                          |
| 4    | `(3,2) -> (2,1) + (2,2)`: tính lại `(2,1)` lần 3           | `(3,2) -> (2,1) + (2,2)`: `(2,1)` lấy từ cache (hit)                          |

Bài toán con bị tính lặp lại; tổng số lời gọi:

- Các bài toán con bị lặp ở GP1: `(3,1)` (2 lần), `(2,1)` (3 lần), `(1,0)` (3 lần), `(1,1)` (3 lần), `(2,0)` (2 lần).
- Tổng số lời gọi: GP1 = **19 lời gọi**; GP2 = **11 trạng thái tính thực sự (misses)** + **3 lần tra cache (hits)** = **14 lời gọi**.
