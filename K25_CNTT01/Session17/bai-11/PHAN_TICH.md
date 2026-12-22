# Phân tích và thiết kế: xếp hạng theo đánh giá

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `summary(counts)` | `counts`: list 5 số nguyên ≥ 0 (số lượt 1 sao…5 sao) | tuple `(tong_sao, so_luot)` | Chỉ được gọi trên counts đã xác nhận hợp lệ qua `is_valid_counts`. |
| `rank_products(products)` | `products`: list các tuple `(ma, counts)` | list chuỗi dòng: có hạng (số thứ tự), chưa có đánh giá (theo mã tăng), bỏ qua (theo thứ tự nhận) | `[0,0,0,0,0]` → nhóm "chưa có đánh giá" (không chia 0); số âm/thiếu mức → "Bỏ qua {ma}: số đánh giá không hợp lệ"; `products = []` → `[]`. |

## 2. So hai điểm trung bình không dùng phép chia

**Hàm so sánh:** `_comes_before(a, b)` với `a = (ma1, _, s1, t1)`, `b = (ma2, _, s2, t2)`.

**Cách so sánh điểm trung bình `s₁/t₁` và `s₂/t₂` mà không chia:**

```
s1/t1 > s2/t2   <=>   s1 * t2 > s2 * t1      (vì t1, t2 > 0)
```

**Chứng minh ngắn:** Bắt từ bất đẳng thức `s₁/t₁ > s₂/t₂`. Vì `t₁ > 0` và `t₂ > 0`, ta nhân hai vế bằng `t₁·t₂` (số dương, không đổi hướng bất đẳng thức) nhận được `s₁·t₂ > s₂·t₁`. Ngược lại cũng suy ngược được. Do đó phép nhân chéo hoàn toàn tương đương với phép chia, nhưng tính toán trên số nguyên chính xác, không bị sai sót do số thực dấu phẩy động hay làm tròn.

**Thứ tự ưu tiên trong `_comes_before`:**
1. `s1*t2 > s2*t1` → `a` trước `b` (điểm cao hơn đứng trước)
2. Nếu bằng (`s1*t2 == s2*t1`): `t1 > t2` → `a` trước `b` (nhiều lượt đánh giá hơn)
3. Nếu vẫn bằng: `ma1 < ma2` → `a` trước `b` (mã nhỏ hơn)

## 3. Giải thuật từng bước và lưu đồ

**Bước B1 – Tách nhóm:** Duyệt từng `(ma, counts)` trong `products`:
- Nếu `not is_valid_counts(counts)` → thêm `ma` vào danh sách `skipped` (theo thứ tự nhận).
- Nếu hợp lệ: gọi `summary(counts)` → `(tong_sao, so_luot)`.
  - Nếu `so_luot == 0` → thêm vào `no_review` (chưa có đánh giá).
  - Nếu `so_luot > 0` → thêm vào `ranked` (có đánh giá, kèm `tong_sao`, `so_luot`).

**Bước B2 – Xếp nhóm có đánh giá:** Chạy merge sort trên `ranked` với hàm so sánh `_comes_before`.

**Bước B3 – Xếp nhóm chưa có đánh giá:** Chạy merge sort trên `no_review` theo mã tăng dần.

**Bước B4 – Sinh dòng đầu ra:**
- Với mỗi sản phẩm trong `ranked` (đã có stt từ 1): `"{stt}. {ma} | {avg:.2f} sao | {so_luot} đánh giá"`
- Với mỗi sản phẩm trong `no_review`: `"- {ma} | chưa có đánh giá"`
- Với mỗi mã trong `skipped`: `"Bỏ qua {ma}: số đánh giá không hợp lệ"`

**Lưu đồ (văn bản):**

```
products (danh sách vào)
    │
    ▼
┌─────────────────────────────┐
│ B1: Duyệt từng sản phẩm     │
│  - không hợp lệ → skipped   │
│  - hợp lệ, so_luot = 0 → no_review
│  - hợp lệ, so_luot > 0 → ranked
└─────────────────────────────┘
    │
    ├────────────► ranked ───────┐
    │                            │ B2: merge_sort theo _comes_before
    ▼                            ▼
  no_review                  ranked đã xếp
    │                            │
    └────────────► no_review ────┘
                         B3: merge_sort theo mã tăng
                            │
                            ▼
                  ┌────────────────────┐
                  │ B4: Ghép 3 nhóm    │
                  │ ranked → no_review → skipped
                  │ thành list dòng    │
                  └────────────────────┘
                            │
                            ▼
                   list dòng kết quả (ra về)
```

## 4. Chọn thuật toán sắp xếp

**Loại dữ liệu:** Danh sách sản phẩm có thể lên đến 1.500 phần tử, giá trị ngẫu nhiên (không có tính chất gần sắp xếp hay ngược). Không biết trước liệu dữ liệu có gần xấp xỉ hay không.

**Thuật toán chọn:** **Merge sort** (O(n log n) trong mọi trường hợp, ổn định).

**Lý do:**
- Giới hạn thời gian 3 giây với n = 1.500. Insertion sort (O(n²)) có thể cần khoảng 1,1 triệu phép so sánh trung bình → dễ vượt thời gian trong Python. Merge sort chỉ cần khoảng 1.500 × log₂(1.500) ≈ 16.500 thao tác, chạy rất nhanh.
- Merge sort là ổn định, nên thứ tự tương đối của các phần tử bằng nhau được giữ (tiện cho quy tắc thứ mục ưu tiên).
- Không dùng `sort()` / `sorted()` theo yêu cầu đề bài.

## 5. Chạy tay kịch bản

Dữ vào:
```
[("SP201",[0,0,1,3,9]), ("SP202",[0,0,0,1,1]), ("SP203",[0,0,1,1,4]),
 ("SP204",[0,0,0,2,2]), ("SP209",[0,0,0,0,0]), ("SP205",[0,0,0,1,2]),
 ("SP210",[1,2,-1,0,3]), ("SP206",[2,0,0,0,0]), ("SP207",[0,0,0,0,0])]
```

| Mã | counts | Tổng sao | Số lượt | Trung bình | Nhóm |
|---|---|---|---|---|---|
| SP201 | [0,0,1,3,9] | 60 | 13 | 60/13 ≈ 4.615 | có hạng |
| SP202 | [0,0,0,1,1] | 9 | 2 | 4.50 | có hạng |
| SP203 | [0,0,1,1,4] | 27 | 6 | 4.50 | có hạng |
| SP204 | [0,0,0,2,2] | 18 | 4 | 4.50 | có hạng |
| SP209 | [0,0,0,0,0] | 0 | 0 | — | chưa có đánh giá |
| SP205 | [0,0,0,1,2] | 14 | 3 | 14/3 ≈ 4.667 | có hạng |
| SP210 | [1,2,-1,0,3] | — | — | — | **không hợp lệ** (có âm) |
| SP206 | [2,0,0,0,0] | 2 | 2 | 1.00 | có hạng |
| SP207 | [0,0,0,0,0] | 0 | 0 | — | chưa có đánh giá |

**Sau B1 (tách nhóm):**
- `ranked`: SP201(60,13), SP202(9,2), SP203(27,6), SP204(18,4), SP205(14,3), SP206(2,2)
- `no_review`: SP209, SP207
- `skipped`: SP210

**Sau B2 (merge_sort ranked theo _comes_before):**
So sánh quan trọng qua nhân chéo:
- SP205 vs SP201: 14×13=182 vs 60×3=180 → 182>180 → SP205 trước
- SP201 vs SP203: 60×6=360 vs 27×13=351 → 360>351 → SP201 trước
- SP203 vs SP204: cùng 4.50 (27×4=108=18×6) → so lượt: 6>4 → SP203 trước
- SP204 vs SP202: cùng 4.50 (18×2=36=9×4) → so lượt: 4>2 → SP204 trước

Kết quả ranked sau xếp: SP205, SP201, SP203, SP204, SP202, SP206

**Sau B3 (no_review theo mã):** SP207, SP209

**Sau B4 (sinh dòng):**

```
1. SP205 | 4.67 sao | 3 đánh giá
2. SP201 | 4.62 sao | 13 đánh giá
3. SP203 | 4.50 sao | 6 đánh giá
4. SP204 | 4.50 sao | 4 đánh giá
5. SP202 | 4.50 sao | 2 đánh giá
6. SP206 | 1.00 sao | 2 đánh giá
- SP207 | chưa có đánh giá
- SP209 | chưa có đánh giá
Bỏ qua SP210: số đánh giá không hợp lệ
```
✓ Khớp hẳn với kịch bản chạy thử của đề.

## 6. Bộ dữ liệu thử

| # | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|---|
| 1 | `[("P1",[0,0,0,0,0]), ("P2",[0,0,0,0,0])]` | `- P1 | chưa có đánh giá`<br>`- P2 | chưa có đánh giá` | `- P1 | chưa có đánh giá`<br>`- P2 | chưa có đánh giá` |
| 2 | `[("X",[1,2,-1,0,3]), ("Y",[1,2,3])]` | `Bỏ qua X: số đánh giá không hợp lệ`<br>`Bỏ qua Y: số đánh giá không hợp lệ` | `Bỏ qua X: số đánh giá không hợp lệ`<br>`Bỏ qua Y: số đánh giá không hợp lệ` |
| 3 | `[("A",[0,0,0,1,1]), ("B",[0,0,0,2,2]), ("C",[0,0,0,1,1])]` | `1. B | 4.50 sao | 4 đánh giá`<br>`2. A | 4.50 sao | 2 đánh giá`<br>`3. C | 4.50 sao | 2 đánh giá` | `1. B | 4.50 sao | 4 đánh giá`<br>`2. A | 4.50 sao | 2 đánh giá`<br>`3. C | 4.50 sao | 2 đánh giá` |
| 4 | `[("M",[0,0,0,1,2]), ("N",[0,0,0,33,67])]` | `1. N | 4.67 sao | 100 đánh giá`<br>`2. M | 4.67 sao | 3 đánh giá` | `1. N | 4.67 sao | 100 đánh giá`<br>`2. M | 4.67 sao | 3 đánh giá` |
| 5 | `[]` | `[]` | `[]` |
| 6 | `[("Z",[5,0,0,0,0]), ("A",[0,0,0,0,5]), ("B",[0,0,0,0,0])]` | `1. A | 5.00 sao | 5 đánh giá`<br>`2. Z | 1.00 sao | 5 đánh giá`<br>`- B | chưa có đánh giá` | `1. A | 5.00 sao | 5 đánh giá`<br>`2. Z | 1.00 sao | 5 đánh giá`<br>`- B | chưa có đánh giá` |

**Phủ bẫy:**
- Bẫy 1 (chưa có đánh giá): mã 1, 6
- Bẫy 2 (bản ghi hỏng): mã 2
- Bẫy 3 (cùng điểm, phân loại lượt + mã): mã 3
- Bẫy 4 (hiển thị giống, điểm khác nhau): mã 4
- Bẫy 5 (hiệu năng): kiểm tra bằng `test_1500_san_pham` (1.500 sản phẩm < 3 giây)

## 7. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| `summary(counts)` | O(1) (vòng lặp cố định 5 lần) | O(1) | Duyệt cố định 5 phần tử, chỉ lưu 2 số tích lũy. |
| `rank_products(products)` | O(n log n) | O(n) | B1 duyệt O(n); merge sort O(n log n) thời gian và O(n) bộ nhớ phụ cho mảng trung gian khi trộn; B4 sinh chuỗi O(n). Tổng cộng O(n log n) thời gian, O(n) bộ nhớ. |

Với n = 1.500, merge sort cần khoảng 16.500 thao tác, chạy dễ dàng trong 3 giây.
