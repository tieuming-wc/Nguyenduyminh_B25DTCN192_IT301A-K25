# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output của từng chức năng

| Chức năng                          | Dữ liệu nhập (kiểu)        | Kết quả in ra khi hợp lệ                                                            | Thông báo trong các bẫy                                                                                        |
| ---------------------------------- | -------------------------- | ----------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | -------------------------- | --- |
| 1. Thêm giá (`add_price`)          | `prices` list, `text` str  | Thêm giá vào cuối, in `Đã thêm phiên <n>.`                                          | Giá ngoài [1.000; 10.000.000] hoặc không phải số nguyên → `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| 2. Xem k phiên (`recent_average`)  | `prices` list, `k` int > 0 | In các giá k phiên gần nhất cách nhau bằng ", ", rồi `Trung bình <k> phiên: <giá>đ` | k không phải số nguyên dương → `Lỗi: Số phiên phải là số nguyên dương`; danh sách rỗng → không in gì           |
| 3. Mua bán tốt nhất (`best_trade`) | `prices` list              | In `Mua phiên <a>, bán phiên <b>: lãi <tiền>đ mỗi cổ phiếu.`                        | Không có lãi > 0 → `Không có cách mua bán nào có lãi.`                                                         |
| 4. Đo hiệu năng (`benchmark`)      | `sizes` tuple of int       | In bảng `n                                                                          | best_trade (ms)                                                                                                | getsizeof list giá (byte)` | -   |
| 5. Thoát                           | -                          | In `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!`            | -                                                                                                              |
| Nhập menu sai                      | -                          | -                                                                                   | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`                                                          |

Hàm nghiệp vụ không gọi `input()`/`print()`; toàn bộ giao diện ở `main.py`.

## 2. Luồng chương trình (mã giả)

```
main():
    prices = make_prices()
    lặp lại:
        in menu chính
        chọn = nhập "Chọn chức năng (1-5): "
        nếu chọn = "1":
            text = nhập "Giá đóng cửa (đồng): "
            thử add_price(prices, text)
            bắt ValueError: in "Lỗi: <thong bao>"; ngược lại in "Đã thêm phiên <n>."
        nếu chọn = "2":
            k_text = nhập "Số phiên: "
            thử chuyển k_text sang int k
            nếu thất bại hoặc k <= 0: in "Lỗi: Số phiên phải là số nguyên dương"; tiếp tục vòng lặp
            (recent, avg) = recent_average(prices, k)
            nếu recent không rỗng:
                in recent các giá cách nhau bằng ", "
                in "Trung bình <len(recent)> phiên: <avg>đ"
        nếu chọn = "3":
            result = best_trade(prices)
            nếu result None: in "Không có cách mua bán nào có lãi."
            ngược lại: (mua, ban, lai) = result; in "Mua phiên <mua>, bán phiên <ban>: lãi <lai>đ mỗi cổ phiếu."
        nếu chọn = "4":
            in tiêu đề bảng; lấy kết quả benchmark(SIZES); in từng hàng
        nếu chọn = "5": in "Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!"; thoát
        khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Thử mọi cặp và một lượt duyệt

| Cách        | Số phép so sánh       | Big-O | Ước tính 500.000 phiên                                       |
| ----------- | --------------------- | ----- | ------------------------------------------------------------ |
| Thử mọi cặp | n×(n−1)/2 ≈ 1.25×10¹¹ | O(n²) | Trên vài giờ, chạy không xong trong thời gian chấp nhận được |
| Một lượt    | n−1 ≈ 500.000         | O(n)  | Dưới 1 giây                                                  |

Chạy tay `best_trade` trên 10 phiên mẫu:
`[97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`

| Phiên | Giá      | Phiên thấp nhất đến đây | Lãi tốt nhất sau phiên này |
| ----- | -------- | ----------------------- | -------------------------- |
| 1     | 97.500đ  | 1 (97.500đ)             | —                          |
| 2     | 98.200đ  | 1 (97.500đ)             | mua 1, bán 2: 700đ         |
| 3     | 96.800đ  | 3 (96.800đ)             | mua 1, bán 2: 700đ         |
| 4     | 95.400đ  | 4 (95.400đ)             | mua 1, bán 2: 700đ         |
| 5     | 99.100đ  | 4 (95.400đ)             | mua 4, bán 5: 3.700đ       |
| 6     | 101.300đ | 4 (95.400đ)             | mua 4, bán 6: 5.900đ       |
| 7     | 100.200đ | 4 (95.400đ)             | mua 4, bán 6: 5.900đ       |
| 8     | 102.800đ | 4 (95.400đ)             | mua 4, bán 8: 7.400đ       |
| 9     | 101.900đ | 4 (95.400đ)             | mua 4, bán 8: 7.400đ       |
| 10    | 103.500đ | 4 (95.400đ)             | mua 4, bán 10: 8.100đ      |

Kết quả: `(4, 10, 8100)` → "Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu."

Thuật toán một lượt duyệt duy trì `min_price` (giá thấp nhất từ phiên 1 đến hiện tại) và phiên của nó; tại mỗi phiên mới, nếu giá >= min_price thì tính lãi và cập nhật best nếu lãi lớn hơn best trước đó. Chỉ cập nhật khi `profit > best_profit` (ngalmente `>=`) nên khi cùng lãi, phiên bán sớm nhất được giữ, và `min_version` chỉ cập nhật khi giá nghiêm hơn thấp nên phiên mua cũng sớm nhất. Bộ nhớ phụ O(1): chỉ lưu vài biến scalar.

## 4. Số đo trên máy của bạn

Phiên bản Python: 3.14, máy đo: Windows

| n       | best_trade (ms) | getsizeof (byte) |
| ------- | --------------- | ---------------- |
| 50.000  | 2.26            | 444376           |
| 100.000 | 4.54            | 800984           |
| 200.000 | 9.28            | 1624056          |

- Khi n gấp đôi, thời gian `best_trade` cũng gấp gần đầy (tuyến tính O(n)); `getsizeof` cũng gấp gần đầy.
- `sys.getsizeof` của list giá **KHÔNG** tính bộ nhớ của các đối số int bên trong: nó chỉ trả về kích thước của đối tượng list (mảng các con trỏ, mỗi con trỏ 8 byte trên 64-bit, cộng overhead của list object). Các đối tượng int được cấp phát riêng biệt ở các vị trí bộ nhớ khác nhau.
