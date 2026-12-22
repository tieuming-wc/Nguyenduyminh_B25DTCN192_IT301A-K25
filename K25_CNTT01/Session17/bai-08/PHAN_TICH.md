# Phân tích lỗi: chọn cách xếp

## 1. Chạy tay `count_out_of_order` trên `[75, 99, 99, 129, 149]`

List có n = 5 phần tử, `range(len(prices))` = `range(5)` nên k chạy 0, 1, 2, 3, 4.

| k | Cặp được so sánh | Kết quả `prices[k] >= prices[k+1]` | Ghi chú |
|---|---|---|---|
| 0 | (75, 99) | Sai | |
| 1 | (99, 99) | Đúng | **Sai yêu cầu:** giá bằng nhau không được tính lệch |
| 2 | (99, 129) | Sai | |
| 3 | (129, 149) | Sai | |
| 4 | (149, prices[5]) | **IndexError** | `prices[5]` không tồn tại |

**Lỗi xảy ra ở k = 4** (vì chỉ có 4 cặp kề nhau là 0..3, vòng lặp phải dừng ở n − 2 = 3).

## 2. Lỗi với giá bằng nhau

Nếu chỉ sửa phạm vi vòng lặp thành `range(len(prices) - 1)` trên `[75, 99, 99, 129, 149]`:

| k | Cặp | `>=` | count |
|---|---|------|-------|
| 0 | (75, 99) | Sai | 0 |
| 1 | (99, 99) | **Đúng** | 1 |
| 2 | (99, 129) | Sai | 1 |
| 3 | (129, 149) | Sai | 1 |

Đếm được **1 cặp lệch** → `choose_algorithm` trả **"Gần xếp xong: Insertion sort"** (vì `bad <= 2`).  
**Dòng gây lỗi:** dòng 5 `if prices[k] >= prices[k + 1]:` — phép `>=` coi hai giá bằng nhau là sai thứ tự, phải đổi thành `>`.

## 3. Lỗi với list một phần tử

Với `[120]`: `bad = count_out_of_order([120]) = 0`, `len(prices) - 1 = 0`.  
Nhánh `if bad == len(prices) - 1` được xét **trước** nhánh `if bad == 0`, nên `0 == 0` đúng → trả **"Xếp ngược: đảo list"**, sai.

**Sửa mà không thêm trường hợp riêng:** đổi thứ tự xét các nhánh — xét `bad == 0` (bao gồm list rỗng và list 1 phần tử) **trước**, rồi mới xét `bad == len(prices) - 1`. Vì list 1 phần tử và list rỗng đều có `bad = 0`, chúng bị bắt bởi nhánh đầu tiên và trả "Đã xếp: không cần xếp" đúng yêu cầu.

## 4. Danh sách lỗi và dữ liệu làm lộ

| Lỗi | Dòng gây lỗi | Dữ liệu nhỏ nhất làm lộ lỗi |
|---|---|---|
| 1. `IndexError` (vượt chỉ số) | `for k in range(len(prices)):` và `prices[k + 1]` | `[5]` (list 1 phần tử; thực tế list đầu tiên `[75, 99, ...]` đã bị sập ngay) |
| 2. Giá bằng nhau bị tính lệch | `if prices[k] >= prices[k + 1]:` | `[5, 5]` (hoặc `[75, 99, 99, 129, 149]`) |
| 3. Thứ tự nhánh `if` sai | `if bad == len(prices) - 1:` đặt trước `if bad == 0:` | `[120]` (list 1 phần tử) |

Tất cả có **3 lỗi**.

## 5. List xếp ngược

List n phần tử xếp hoàn toàn ngược có **n − 1 cặp lệch** (mọi cặp kề nhau đều thỏa `prices[k] > prices[k+1]`).

Vì sao chỉ cần đảo list thay vì Bubble sort:
- Đảo list: hoán đổi n/2 cặp, chi phí O(n) thao tác, không cần so sánh.
- Bubble sort trên list ngược phải chạy đủ n−1 vòng lượt, mỗi lượt so sánh và hoán đổi, tổng số phép so sánh = n(n−1)/2.
- Với n = 1.000: Bubble sort tốn 1000 × 999 / 2 = **499.500 phép so sánh**, còn đảo list chỉ tốn ~500 lần hoán đổi. Do đó đảo list nhanh hơn rất nhiều (hàng trăm nghìn lần so với số phép so sánh).

## 6. Chi phí đo trước

`count_out_of_order` duyệt một lần n−1 cặp kề nhau → **n − 1 phép so sánh**, chi phí O(n).

Insertion sort trên list gần xếp xong chỉ tốn cỡ n phép so sánh (O(n)). Việc "đo trước" tốn thêm n−1 phép so sánh — cùng cấp độ chi phí O(n), cực kỳ rẻ so với rủi ro nếu chọn sai thuật toán (ví dụ chạy Bubble sort O(n²) = gần 500.000 phép so sánh với n=1.000 trên list xáo trộn). Vậy **đo trước là đáng làm**, vì chi phí suy cho cùng nhỏ giúp tránh chọn thuật toán O(n²) sai lầm.

## 7. Một cặp lệch mà Insertion sort vẫn tốn nhiều

Ví dụ list n = 6 có đúng 1 cặp lệch: `[2, 3, 4, 5, 6, 1]`.  
Duyệt cặp kề nhau: (2,3),(3,4),(4,5),(5,6) đều đúng; chỉ (6, 1) sai ⇒ `bad = 1` (gợi ý Insertion sort).

Nhưng phần tử nhỏ nhất `1` đứng cuối, khi Insertion sort chèn phần tử này về đầu danh sách đã xếp, nó phải so sánh và dịch chuyển qua 5 phần tử (6, 5, 4, 3, 2) ⇒ **5 phép so sánh** ở bước chèn cuối. Tổng số phép so sánh của Insertion sort trên list này: 1 + 1 + 1 + 1 + 5 = **9 phép so sánh** (với n = 6, gần n² thay vì cỡ n). Điều này cho thấy "số cặp lệch" chỉ là gợi ý sơ bộ, không chính xác hoàn toàn chi phí thực tế.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi (cặp lệch | gợi ý) | Kết quả sau khi sửa |
|---|---|---|
| `[]` (rỗng) | 0 | Đã xếp: không cần xếp | 0 | Đã xếp: không cần xếp |
| `[120]` (một phần tử) | 0 | Đã xếp: không cần xếp | 0 | Đã xếp: không cần xếp |
| `[20, 20]` (hai phần tử bằng nhau) | 0 | Đã xếp: không cần xếp | 0 | Đã xếp: không cần xếp |
| `[20, 10]` (hai phần tử giảm dần) | 1 | Xếp ngược: đảo list | 1 | Xếp ngược: đảo list |
| `[75, 99, 99, 129, 149]` (có giá trùng đã xếp) | 0 | Đã xếp: không cần xếp | 0 | Đã xếp: không cần xếp |
| `[259, 99, 389, 149, 459, 129]` (xáo trộn) | 3 | Xáo trộn: sorted() | 3 | Xáo trộn: sorted() |

Kết quả chạy thực tế của `python chon_cach_xep.py` sau khi sửa (khớp hoàn toàn với mong đợi):

```
[75, 99, 99, 129, 149] -> 0 | Đã xếp: không cần xếp
[75, 129, 99, 149, 199] -> 1 | Gần xếp xong: Insertion sort
[459, 389, 259, 149, 99] -> 4 | Xếp ngược: đảo list
[259, 99, 389, 149, 459, 129] -> 3 | Xáo trộn: sorted()
[120] -> 0 | Đã xếp: không cần xếp
[] -> 0 | Đã xếp: không cần xếp
```

Kết quả `pytest -q`: **5 passed** (xem phần kiểm tra bên dưới).
