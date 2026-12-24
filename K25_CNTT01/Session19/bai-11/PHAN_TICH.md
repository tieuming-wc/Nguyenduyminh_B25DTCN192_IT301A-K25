# Phân tích và thiết kế: xếp hạng theo đánh giá

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `summary` | `counts`: `list[int]` (5 phần tử) | `(tổng_sao, tổng_lượt)` | `[0, 0, 0, 0, 0]` -> `(0, 0)` |
| `rank_products` | `products`: `list[(str, list[int])]` | `list[str]` gồm nhóm có hạng -> chưa đánh giá -> bỏ qua | `[]` -> `[]`; `[0,0,0,0,0]` -> `- <MÃ> \| chưa có đánh giá`; hỏng/âm/thiếu 5 mức -> `Bỏ qua <MÃ>: số đánh giá không hợp lệ` |

## 2. So hai điểm trung bình không dùng phép chia

- Với $t_1, t_2 > 0$, phép so $\frac{s_1}{t_1} > \frac{s_2}{t_2}$ tương đương với **$s_1 \cdot t_2 > s_2 \cdot t_1$** (nhân hai vế với $t_1 \cdot t_2 > 0$ không đổi chiều bất đẳng thức).
- Cách này chỉ dùng số nguyên, tránh hoàn toàn sai số dấu phẩy động và sai số làm tròn (như `14/3 ≈ 4.6667` với `467/100 = 4.67`).
- Nếu $s_1 \cdot t_2 == s_2 \cdot t_1$: xét $t_1 > t_2$ (nhiều đánh giá hơn đứng trước); vẫn bằng thì xét `code_1 < code_2`.

## 3. Giải thuật từng bước và lưu đồ

- **B1**: Khởi tạo 3 list: `ranked`, `unrated`, `invalid`.
- **B2**: Duyệt từng `(code, counts)` trong `products`:
  - Không hợp lệ (`not is_valid_counts(counts)`) -> thêm `code` vào `invalid`.
  - Hợp lệ: tính `stars, total = summary(counts)`; nếu `total == 0` -> thêm `code` vào `unrated`, ngược lại -> thêm `(code, stars, total)` vào `ranked`.
- **B3**: Sắp xếp `ranked` theo `_comes_before`, sắp xếp `unrated` theo mã tăng dần (dùng Insertion sort).
- **B4**: Định dạng từng nhóm thành chuỗi và trả về list kết quả.

```text
[Duyệt products] -> (Hợp lệ?) --Sai--> [invalid]
                       | Đúng
                 (total == 0?) --Đúng--> [unrated]
                       | Sai
                    [ranked]
-> [Insertion sort ranked & unrated] -> [Tạo list dòng trả về]
```

## 4. Chọn thuật toán sắp xếp

Chọn **Insertion sort** vì dữ liệu sản phẩm theo danh mục có thể gần có thứ tự hoặc kích thước vừa phải (1.500 sản phẩm), thuật toán ổn định, bộ nhớ phụ $O(1)$ tại chỗ, và chạy thực tế 1.500 sản phẩm dưới 0.1 giây.

## 5. Chạy tay kịch bản

| Mã | Tổng sao | Số lượt | Nhóm |
|---|---|---|---|
| `SP201` | 60 | 13 | Có hạng (`4.62`) |
| `SP202` | 9 | 2 | Có hạng (`4.50`) |
| `SP203` | 27 | 6 | Có hạng (`4.50`) |
| `SP204` | 18 | 4 | Có hạng (`4.50`) |
| `SP209` | 0 | 0 | Chưa có đánh giá |
| `SP205` | 14 | 3 | Có hạng (`4.67`) |
| `SP210` | — | — | Bỏ qua (có `-1`) |
| `SP206` | 2 | 2 | Có hạng (`1.00`) |
| `SP207` | 0 | 0 | Chưa có đánh giá |

Quá trình Insertion sort trên `ranked` (ban đầu `[SP201, SP202, SP203, SP204, SP205, SP206]`):
- `i=1` (`SP202`, `4.50 < 4.62`): `[SP201, SP202, SP203, SP204, SP205, SP206]`
- `i=2` (`SP203`, `4.50`, 6 lượt > 2 lượt): `[SP201, SP203, SP202, SP204, SP205, SP206]`
- `i=3` (`SP204`, `4.50`, 4 lượt): `[SP201, SP203, SP204, SP202, SP205, SP206]`
- `i=4` (`SP205`, `4.67` lên đầu): `[SP205, SP201, SP203, SP204, SP202, SP206]`
- `i=5` (`SP206`, `1.00` giữ cuối): `[SP205, SP201, SP203, SP204, SP202, SP206]`

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[]` | `[]` | `[]` |
| `[("P9", [0,0,0,0,0]), ("P2", [0,0,0,0,0])]` | `["- P2 \| chưa có đánh giá", "- P9 \| chưa có đánh giá"]` | Khớp |
| `[("P5", [1,2,-1,0,3]), ("P6", [1,2,3])]` | `["Bỏ qua P5: ...", "Bỏ qua P6: ..."]` | Khớp |
| `[("SP202", [0,0,0,1,1]), ("SP204", [0,0,0,2,2]), ("SP200", [0,0,0,1,1])]` | `SP204` -> `SP200` -> `SP202` | Khớp |
| `[("X", [0,0,0,1,2]), ("Y", [0,0,0,33,67])]` | `Y` đứng trước `X` (cùng hiện `4.67`) | Khớp |
| `1.500` sản phẩm ngẫu nhiên | Đứng đầu đúng, `< 3s` | `6 passed in 0.09s` |

## 7. Độ phức tạp

- `summary(counts)`: Thời gian **O(1)** (cố định 5 mức sao), bộ nhớ phụ **O(1)**.
- `rank_products(products)`: Thời gian **O(n²)** (trường hợp xấu nhất của Insertion sort, tốt nhất **O(n)**), bộ nhớ phụ **O(n)** để lưu các nhóm và danh sách dòng kết quả.
