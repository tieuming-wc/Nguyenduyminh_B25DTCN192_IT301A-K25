# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output của từng chức năng

| Chức năng | Input (kiểu) | Kết quả hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách (`show_orders`) | `orders`: list đơn | In `<i>. <mã> | <trạng thái> | <tiền>` từng đơn, rồi `Tổng: <n> đơn`; danh sách rỗng in `Chưa có đơn nào.` | Không báo lỗi khi rỗng |
| 2. Nhận đơn (`add_order`) | `orders`, `code` (str), `amount_text` (str) | Thêm `[mã, "MOI", số tiền]` vào cuối, trả về đơn đã thêm | Mã sai dạng → `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`; tiền không phải số nguyên dương → `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Hủy đơn (`cancel_order`) | `orders`, `code` (str) | Chuyển mọi đơn mã đó đang "MOI" sang "HUY", trả về số đơn đã hủy | Không có đơn đó đang chờ (hoặc đã hủy) → `Lỗi: Không có đơn <MÃ> đang chờ` |
| 4.1 Bỏ đơn hủy (`drop_cancelled`) | `orders` | Bỏ hết "HUY", giữ thứ tự "MOI", trả về số đã bỏ | Rỗng → 0, không lỗi |
| 4.2 Gộp đơn trùng liền nhau (`merge_duplicates`) | `orders` | Giữ đơn đầu mỗi nhóm mã liền nhau, trả về số đã bỏ | `A, B, A` không gộp gì; rỗng → 0 |
| 4.3 Đảo thứ tự (`reverse_in_place`) | `orders` | Đảo ngược tại chỗ | Một đơn → không đổi; rỗng → không lỗi |
| 5. Thoát | - | In `Đã chốt danh sách đơn. Tạm biệt!`, kết thúc chương trình | - |
| Nhập menu sai (chính/phụ) | - | - | `Lựa chọn không hợp lệ.` / `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình (mã giả)

```
main():
    orders = make_orders()
    lặp lại:
        in menu chính
        chọn = nhập "Chọn chức năng (1-5): "
        nếu chọn = "1": show_orders(orders)
        nếu chọn = "2":
            code = nhập "Mã đơn: "; amount_text = nhập "Số tiền: "
            thử add_order(orders, code, amount_text)
            bắt ValueError: in "Lỗi: <thông báo>"
        nếu chọn = "3":
            code = nhập "Mã đơn: "
            thử cancel_order(orders, code)
            bắt ValueError: in "Lỗi: <thông báo>"; ngược lại in "Đã hủy <k> đơn."
        nếu chọn = "4":
            in menu phụ; nhập "Chọn thao tác: "
            "1": k = drop_cancelled(orders); in "Đã bỏ <k> đơn hủy. Còn <n> đơn."
            "2": k = merge_duplicates(orders); in "Đã gộp <k> đơn trùng. Còn <n> đơn."
            "3": reverse_in_place(orders); in "Đã đảo thứ tự danh sách."
            khác: in "Lựa chọn không hợp lệ."
        nếu chọn = "5": in "Đã chốt danh sách đơn. Tạm biệt!"; thoát
        khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

Hàm nghiệp vụ không gọi `input()`/`print()`; toàn bộ giao diện ở `main.py`.

## 3. Chạy tay `compact` trên 9 đơn mẫu

Danh sách khởi đầu (chỉ số 0..8):
`[PC1001(M), PC1002(H), PC1003(M), PC1003(M), PC1004(H), PC1005(M), PC1005(M), PC1005(M), PC1006(M)]`

Thuật toán: chỉ đọc `read` chạy từ 0 đến 8; chỉ ghi `write` chỉ tiến về phía trước khi gặp đơn "MOI";
đơn "HUY" được giữ tham chiếu để ghi vào đuôi sau khi duyệt xong. `orders[write] = orders[read]` chỉ thực hiện
khi `read != write` (bỏ qua ghi tự vào chính vị trí đó). Đếm số lần gán chỉ khi thực sự ghi vào vị trí khác.

| Chỉ số đọc | Chỉ số ghi (sau bước) | Danh sách mã sau bước | Số lần gán (tích lũy) |
|---|---|---|---|
| - (khởi đầu) | - | PC1001 PC1002 PC1003 PC1003 PC1004 PC1005 PC1005 PC1005 PC1006 | 0 |
| 0 (PC1001 MOI) | 1 (ghi tự tại 0, bỏ qua) | PC1001 PC1002 PC1003 PC1003 PC1004 PC1005 PC1005 PC1005 PC1006 | 0 |
| 1 (PC1002 HUY) | 1 (lưu vào nhóm HUY) | (không đổi) | 0 |
| 2 (PC1003 MOI) | 2 (`orders[1] = orders[2]`) | PC1001 PC1003 PC1003 PC1003 PC1004 PC1005 PC1005 PC1005 PC1006 | 1 |
| 3 (PC1003 MOI) | 3 (`orders[2] = orders[3]`) | PC1001 PC1003 PC1003 PC1003 PC1004 PC1005 PC1005 PC1005 PC1006 | 2 |
| 4 (PC1004 HUY) | 3 (lưu HUY) | (không đổi) | 2 |
| 5 (PC1005 MOI) | 4 (`orders[3] = orders[5]`) | PC1001 PC1003 PC1003 PC1005 PC1004 PC1005 PC1005 PC1005 PC1006 | 3 |
| 6 (PC1005 MOI) | 5 (`orders[4] = orders[6]`) | PC1001 PC1003 PC1003 PC1005 PC1005 PC1005 PC1005 PC1005 PC1006 | 4 |
| 7 (PC1005 MOI) | 6 (`orders[5] = orders[7]`) | PC1001 PC1003 PC1003 PC1005 PC1005 PC1005 PC1005 PC1005 PC1006 | 5 |
| 8 (PC1006 MOI) | 7 (`orders[6] = orders[8]`) | PC1001 PC1003 PC1003 PC1005 PC1005 PC1005 PC1006 PC1005 PC1006 | 6 |
| - (ghi HUY PC1002) | 8 (`orders[7] = PC1002`) | PC1001 PC1003 PC1003 PC1005 PC1005 PC1005 PC1006 PC1002 PC1006 | 7 |
| - (ghi HUY PC1004) | 9 (`orders[8] = PC1004`) | PC1001 PC1003 PC1003 PC1005 PC1005 PC1005 PC1006 PC1002 PC1004 | 8 |

Kết quả: 7 đơn "MOI" ở đầu giữ thứ tự, 2 đơn "HUY" ở cuối. Trả về `(7, 8)`.

## 4. `remove` trong vòng lập và dồn tại chỗ

| Cách làm | Số phần tử bị dịch | Big-O |
|---|---|---|
| `remove` trong vòng lập | Mỗi `remove` tìm mã (dịch phần tử sau để kín khoảng trống). Xoá `k` đơn trong danh sách `n` đơn → tổng khoảng `k × n / 2` phần tử bị dịch (trường hợp xoá từ phía trước liên tục). Với `n = 200.000`, `k = 100.000` → trên 10 tỷ phép dịch. | O(k × n) — tương bộ, treo phút đến tiếng |
| Dồn tại chỗ (`drop_cancelled`) | Mỗi đơn được đọc và ghi vào vị trí mới tối đa 1 lần → `n` đọc + tối đa `n` ghi. Với 200.000 đơn → khoảng 200.000 thao tác, chạy dưới một giây. | O(n) |

`del orders[write:]` ở cuối chỉ chạy một lần: vì các đơn "MOI" đã được dồn về đầu `[0, write)`, phần còn lại `[write:]` là các đơn "HUY" (bản sao/stale) cần loại bỏ. Cắt một mũi ở cuối list chỉ thu nhỏ kích thước danh sách (không cần dịch phần tử nào vì không có phần tử sau đoạn bị cắt) → chi phí O(1), chạy một lần là chấp nhận hoàn toàn và không làm thay đổi phức tạp tổng O(n).