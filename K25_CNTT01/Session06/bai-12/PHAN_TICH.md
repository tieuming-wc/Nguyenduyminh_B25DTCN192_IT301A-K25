# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `remove_cancelled(orders)` | `orders`: list các bộ `(mã, trạng thái)` | số đơn đã xóa (int); `orders` được sửa tại chỗ, giữ thứ tự đơn còn lại | Không đơn hủy: 0, list nguyên vẹn; Toàn bộ hủy: n, list rỗng `[]`; List rỗng: 0 |
| `keep_last(orders, k)` | `orders`: list; `k`: int | số đơn đã bỏ (int); `orders` chỉ còn k đơn cuối, cùng thứ tự | `k >= n`: 0, list nguyên vẹn; `k <= 0`: n, list rỗng `[]` |
| `cleanup_message(orders, k)` | `orders`: list; `k`: int | chuỗi `"Đã xóa A đơn hủy, bỏ B đơn cũ, còn C đơn."` | Tuân theo hai hàm trên |

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

Bản cũ duyệt list và gọi `orders.remove(order)` mỗi khi gặp đơn hủy.

Chạy tay trên ví dụ `[GF1(DONE), GF2(CANCELLED), GF3(" cancelled "), GF4(DONE), GF5(PENDING), GF6(Cancelled), GF7(DONE)]`:

- Duyệt đến GF2 (hủy) → `remove(GF2)`: list dồn thành `[GF1, GF3, GF4, GF5, GF6, GF7]`, con trỏ duyệt tiếp ở phần tử kế tiếp (bị dịch sang vị trí của GF2 cũ) → **bỏ sót GF3** vì GF3 đã được dịch vào vị trí vừa qua.
- Còn GF6 cũng bị bỏ sót cùng lý do nếu nó đứng sau một đơn hủy vừa bị remove.

Vì mỗi `remove` quét lại từ đầu và dồn toàn bộ phần sau, với n đơn và m đơn hủy chi phí kém xấp xỉ O(n·m), không đáp ứng 1 giây cho 200.000 đơn.

Số tham chiếu phải dịch khi xóa 1 đơn ở vị trí i bằng `remove`: n − i − 1 tham chiếu được dồn sang trái. Nếu xóa m đơn, tổng khoảng O(n·m) tham chiếu dịch.

## 3. Cách dọn một lượt; chạy tay ví dụ

Thuật toán hai con trỏ (read/write) trong `remove_cancelled`: `read` quét từng đơn, `write` chỉ tiến khi đơn không hủy.

| Bước | Chỉ số đọc (read) | Đơn tại read | Chỉ số ghi (write) | Hành động | List sau bước |
|---|---|---|---|---|---|
| 0 | 0 | GF1 (DONE) | 0 | ghi GF1 → write=1 | `[GF1, GF2, GF3, GF4, GF5, GF6, GF7]` |
| 1 | 1 | GF2 (HỦY) | 1 | bỏ qua | `[GF1, GF2, GF3, GF4, GF5, GF6, GF7]` |
| 2 | 2 | GF3 (HỦY) | 1 | bỏ qua | `[GF1, GF2, GF3, GF4, GF5, GF6, GF7]` |
| 3 | 3 | GF4 (DONE) | 1 | ghi GF4 → write=2 | `[GF1, GF4, GF3, GF4, GF5, GF6, GF7]` |
| 4 | 4 | GF5 (PENDING) | 2 | ghi GF5 → write=3 | `[GF1, GF4, GF5, GF4, GF5, GF6, GF7]` |
| 5 | 5 | GF6 (HỦY) | 3 | bỏ qua | `[GF1, GF4, GF5, GF4, GF5, GF6, GF7]` |
| 6 | 6 | GF7 (DONE) | 3 | ghi GF7 → write=4 | `[GF1, GF4, GF5, GF7, GF5, GF6, GF7]` |

Cuối cùng `del orders[4:]` cắt phần thừa → `[GF1, GF4, GF5, GF7]`, xóa 3 đơn. ✓
Hai đơn hủy GF2, GF3 đứng liền nhau đều được bỏ qua vì `write` không tiến khi gặp hủy, không bao giờ "nhảy qua" một đơn chưa xem.

## 4. keep_last có ghi đè không

**Không bị ghi đè đơn chưa kịp dời.**

Khi `0 < k < n`, ta sao chép đoạn cuối `[n-k .. n-1]` lên đầu `[0 .. k-1]` theo chiều trước-sau:
`orders[i] = orders[n-k+i]` với `i = 0 .. k-1`.

Chỉ số đọc là `n-k+i`. Mọi chỉ số ghi đã thực hiện là `<= i`. Vì `n-k > 0` (trường hợp k < n), ta có `n-k+i > i`, nên chỉ số đọc luôn lớn hơn mọi chỉ số ghi đã qua → phần tử nguồn chưa từng bị ghi đè trước khi được đọc. Sau đó `del orders[k:]` cắt phần thừa. Ví dụ `[1,2,3,4]`, k=3 → sao chép orders[1],orders[2],orders[3] vào orders[0],orders[1],orders[2] → `[2,3,4,4]`, cắt → `[2,3,4]`. Đúng.

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[GF1(DONE), GF2(CAN), GF3(" cancelled "), GF4(DONE), GF5(PENDING), GF6(Cancelled), GF7(DONE)]` + remove_cancelled | 3; `[GF1, GF4, GF5, GF7]` | 3; `[GF1, GF4, GF5, GF7]` |
| `[A(DONE)]` + remove_cancelled | 0; `[A(DONE)]` | 0; `[A(DONE)]` |
| `[A(CAN), B("cancelled")]` + remove_cancelled | 2; `[]` | 2; `[]` |
| `[]` + remove_cancelled | 0; `[]` | 0; `[]` |
| `[1,2,3]` + keep_last(5) | 0; `[1,2,3]` | 0; `[1,2,3]` |
| `[1,2,3]` + keep_last(0) | 3; `[]` | 3; `[]` |
| `[1,2]` + keep_last(-4) | 2; `[]` | 2; `[]` |
| 200.000 đơn (k%3==0 hủy) + cleanup_message(...,1000) | "Đã xóa 66667 đơn hủy, bỏ 132333 đơn cũ, còn 1000 đơn." | "Đã xóa 66667 đơn hủy, bỏ 132333 đơn cũ, còn 1000 đơn." |

Tất cả bộ dữ liệu trên đều chạy đúng (khớp kết quả mong đợi và xuất ở cả `python loc_don.py` lẫn `pytest`).

## 6. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ (dùng `remove` trong vòng lặp) | O(n·m) với m = số đơn hủy (kém xấp xỉ O(n²) nếu nhiều đơn hủy) | O(1) |
| `remove_cancelled` | O(n) — duyệt mỗi đơn đúng 1 lần | O(1) |
| `keep_last` | O(n) — sao chép k phần tử rồi cắt | O(1) |

Lệnh cắt đuôi (`del orders[write:]` / `del orders[k:]`) xóa phần thừa ở cuối list. Trong CPython đây là thao tác O(số phần tử bị cắt) nhưng tổng cộng không vượt quá O(n), và quan trọng hơn là **không làm thay đổi Big-O tổng thể** vì phần cắt chỉ diễn ra một lần duyệt sau vòng lặp chính O(n); tổng vẫn là O(n).
