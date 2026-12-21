# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output của từng chức năng

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tạo đơn | phone_text, items_text (str) | Trả mã đơn DTxxxx; in "Đã tạo đơn DTxxxx." | Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0 / Dòng thuốc sai dạng: <phần sai> / Thuốc lặp trong đơn: <MÃ> |
| 2a. Danh sách đơn | phone_text (str) | In "Các đơn: DT0001, DT0003" | Lỗi: Khách <số> chưa có đơn |
| 2b. Thuốc mua nhiều nhất | phone_text (str) | In "Mua nhiều nhất: VITC (4)" | Lỗi: Khách <số> chưa có đơn |
| 3. Hủy đơn | order_text (str) | In "Đã hủy đơn của khách <số>." | Lỗi: Không có đơn <MÃ> |
| 4. Thoát | — | In "Đang lưu N đơn. Tạm biệt!" | — |

### Các bẫy dữ liệu (Edge Cases)

| Bẫy | Mô tả | Xử lý |
|---|---|---|
| Bẫy 1 | Thuốc lặp viết khác kiểu (`PARA x1, VITC x2, para x3`) | Chuyển mã về in hoa trước khi kiểm tra trùng bằng set → "Thuốc lặp trong đơn: PARA" |
| Bẫy 2 | Dòng thuốc sai dạng: thiếu x, số lượng 0/11, mã quá ngắn, ký tự lạ, dòng rỗng | Regex kiểm tra định dạng và giới hạn → "Dòng thuốc sai dạng: <phần sai>" |
| Bẫy 3 | Mã đơn liên tục | Cấp mã sau khi dữ liệu hợp toàn bộ; đơn lỗi không tăng bộ đếm |
| Bẫy 4 | Hủy hết đơn của khách; hủy lại đơn đã hủy | Xóa khách khỏi by_phone khi rỗng; tra cứu → "Chưa có đơn"; hủy lại → "Không có đơn" |
| Bẫy 5 | 30.000 đơn / 3.000 khách / 3.000 lần tra trong 3 giây | orders_of tra O(1) qua dict by_phone, không duyệt toàn bộ đơn |

## 2. Luồng chương trình (mã giả)

```
main():
    book = make_book()          # 3 đơn mẫu
    lặp vô hạn:
        in menu chính
        chọn = input("Chọn chức năng (1-4): ")

        nếu chọn == "1":        # Tạo đơn
            phone_text = input("Số điện thoại: ")
            nếu phone không hợp lệ:
                in "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
                quay lại đầu vòng lặp
            items_text = input("Thuốc: ")
            thử add_order(book, phone, items_text):
                in "Đã tạo đơn {mã}."
            trừ ValueError as e:
                in "Lỗi: {e}"; quay lại đầu vòng lặp

        nếu chọn == "2":        # Tra cứu theo khách
            phone_text = input("Số điện thoại: ")
            nếu phone không hợp lệ:
                in "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
                quay lại đầu vòng lặp
            has_orders = phone trong by_phone và danh sách không rỗng
            nếu không có đơn: in "Lỗi: Khách {phone} chưa có đơn"
            in menu phụ (1. Danh sách đơn  2. Thuốc mua nhiều nhất)
            sub = input("Chọn: ")
            nếu sub == "1":
                nếu không có đơn: in "Lỗi: Khách {phone} chưa có đơn"
                khác: in "Các đơn: {danh sách mã}"
            nếu sub == "2":
                nếu không có đơn: in "Lỗi: Khách {phone} chưa có đơn"
                khác: in "Mua nhiều nhất: {mã} ({tổng})"
            khác: in "Lựa chọn không hợp lệ."

        nếu chọn == "3":        # Hủy đơn
            order_text = input("Mã đơn: ")
            thử cancel_order(book, order_text) → phone:
                in "Đã hủy đơn của khách {phone}."
            trừ ValueError as e:
                in "Lỗi: {e}"; quay lại đầu vòng lặp

        nếu chọn == "4":        # Thoát
            in "Đang lưu {số đơn} đơn. Tạm biệt!"; thoát
        khác:
            in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Hàm nghiệp vụ (`don_thuoc.py`) không gọi `input()` / `print()`; tất cả I/O tập trung trong `main()`.

## 3. Hai dict sau từng thao tác của màn hình mẫu

Book: `{"orders": {mã: {phone, items}}, "by_phone": {phone: [mã, ...]}, "next": int}`

| Thao tác (theo màn hình mẫu) | orders | by_phone |
|---|---|---|
| Ban đầu (`make_book`) | DT0001:{0912345678,[PARA×2,VITC×1]}<br>DT0002:{0987654321,[AMOX×1]}<br>DT0003:{0912345678,[VITC×3]} | 0912345678:[DT0001,DT0003]<br>0987654321:[DT0002] |
| next = 4 | | |
| Tra cứu 0912345678 → chọn 1 | (không đổi) | (không đổi) |
| Tra cứu 0912345678 → chọn 2 | (không đổi) | (không đổi) |
| Tạo đơn 0987654321, PARA x1, VITC x2, para x3 → LỖI lặp | (không đổi, next=4) | (không đổi) |
| Tạo đơn 0987654321, AMOX 2 → LỖI dạng | (không đổi, next=4) | (không đổi) |
| Tạo đơn 0987 654 321, AMOX x2 → tạo DT0004 | + DT0004:{0987654321,[AMOX×2]} | 0987654321:[DT0002,DT0004] |
| next = 5 | | |
| Tra cứu 0900000000 → chưa có đơn | (không đổi) | (không đổi) |
| Tạo đơn với số '2' → lỗi format | (không đổi) | (không đổi) |
| Tra cứu 0912345678 → chọn 3 (invalid sub) | (không đổi) | (không đổi) |
| Hủy đơn dt0001 | xóa DT0001 | 0912345678:[DT0003] |
| Hủy đơn DT0009 → LỖI không có đơn | (không đổi) | (không đổi) |
| Tra cứu 0912345678 → chọn 1 | (không đổi) | 0912345678:[DT0003] |
| Chọn 5 (invalid main) | (không đổi) | (không đổi) |
| Thoát | — | — |

## 4. Vì sao tạo mã đơn sau khi đã kiểm tra xong dữ liệu; Big-O

**Vì sao tạo mã đơn sau khi kiểm tra:**
1. **Mã đơn liên tục (Bẫy 3):** Nếu cấp mã trước rồi kiểm tra sau, đơn bị từ chối sẽ làm mã đơn "nhảy" (bỏ qua số). Việc kiểm tra dữ liệu trước và chỉ cấp mã khi hợp toàn bộ đảm bảo dãy mã liên tục không kẽ.
2. **Tránh trạng thái không nhất quán:** Nếu cấp mã rồi mới kiểm tra và đơn bị từ chối, sẽ có mã đơn "lơ lửng" không gắn với đơn nào trong `orders`.

**Big-O tra đơn theo khách:**
- Cách cũ (duyệt list toàn bộ đơn): O(n) với n = tổng số đơn (30.000 → 30.000 phép so sánh mỗi lần tra).
- Cách mới (dict `by_phone`): O(1) truy cập khóa `phone` trong dict, trả về danh sách mã đơn đã gom sẵn. 3.000 lần tra × O(1) thay vì 3.000 × 30.000 = 90.000.000 phép so sánh, dễ hoàn thành trong 3 giây.
