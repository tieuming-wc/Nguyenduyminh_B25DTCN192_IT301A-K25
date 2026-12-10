# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lệnh chờ | — | `<mã> | <tài khoản> | <số tiền>đ` từng lệnh<br>`Tổng: <n> lệnh, <tổng>đ` | — |
| 2. Nhập lệnh | `Tài khoản nhận:` (chuỗi), `Số tiền:` (chuỗi) | `Đã nhập LCxxxx: <tiền>đ. Còn <n> lệnh chờ.` | `Lỗi: Số tài khoản phải gồm 13 chữ số`<br>`Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000` |
| 3. Xử lý lệnh | `Số lệnh xử lý:` (chuỗi) | `Đã xử lý LCxxxx: <tiền>đ` từng lệnh<br>`Còn <n> lệnh chờ.` | `Lỗi: Số lệnh phải là số nguyên dương`<br>`Lỗi: Không có lệnh chờ xử lý` |
| 4. Đo so sánh | — | `n | pop(0) (ms) | remove_first (ms)`<br>`Bộ nhớ mỗi phần tử: list <b> byte, node <b> byte` | — |
| 5. Thoát | — | `Agribank cảm ơn quý khách!` | — |
| Menu chính sai | `Chọn chức năng (1-5):` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
BẮT ĐẦU
  line = make_line()  // 4 lệnh mẫu LC0001..LC0004
  LẶP:
    In menu chính
    Đọc lựa chọn (1-5)
    Nếu lựa chọn không phải 1-5:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
      Tiếp tục lặp
    Nếu = 1 (Xem lệnh chờ):
      Duyệt từ head, in từng dòng "<mã> | <tk> | <tiền>đ"
      In "Tổng: <n> lệnh, <tổng tiền>đ"
    Nếu = 2 (Nhập lệnh):
      Đọc "Tài khoản nhận: ", Đọc "Số tiền: "
      Gọi submit(line, account, amount)
      In "Đã nhập <mã>: <tiền>đ. Còn <n> lệnh chờ."
      Nếu ValueError: In "Lỗi: <thông báo>"
    Nếu = 3 (Xử lý lệnh):
      Đọc "Số lệnh xử lý: "
      Gọi process(line, k_text)
      In từng dòng "Đã xử lý <mã>: <tiền>đ"
      In "Còn <n> lệnh chờ."
      Nếu ValueError: In "Lỗi: <thông báo>"
    Nếu = 4 (Đo so sánh):
      Gọi bench_drain((10000, 20000, 40000))
      In bảng n | pop(0) | remove_first
      Gọi memory_per_item(), in bộ nhớ mỗi phần tử
    Nếu = 5 (Thoát):
      In "Agribank cảm ơn quý khách!"
      KẾT THÚC
```

## 3. Thời gian

Phiên bản Python: 3.14.5, máy: Windows ASUS

| Thao tác | list (pop(0)) | Danh sách liên kết (remove_first) | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | O(n) | O(1) | pop(0) phải dời n-1 phần tử còn lại; remove_first chỉ thay đổi head |
| Lấy hết n phần tử | O(n²) | O(n) | n lần pop(0) mỗi lần O(n) = O(n²); n lần remove_first mỗi lần O(1) = O(n) |

Kết quả số đo trên máy (n = 10.000, 20.000, 40.000):

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 522.2 | 11.5 |
| 20.000 | 2402.8 | 17.8 |
| 40.000 | 12373.1 | 32.1 |

Khi n gấp đôi (nhân 2):
- pop(0): tăng khoảng 4.6–5.1 lần → phù hợp O(n²) (vì 2² = 4)
- remove_first: tăng khoảng 1.5–1.8 lần → gần tuyến tính O(n) (vì 2¹ = 2)

## 4. Bộ nhớ

| Loại | Byte mỗi phần tử |
|---|---|
| Ô list | 8.0 byte |
| Node | 136 byte |

Node tốn hơn vì mỗi node là một đối tượng Python chứa:
- `__dict__` để lưu các thuộc tính (`value`, `next`)
- Overhead của đối tượng Python (type pointer, refcount, v.v.)
- Hai tham chiếu (`value` và `next`) trong `__dict__`

Còn một ô list chỉ là một con trỏ (8 byte trên 64-bit) trỏ đến đối tượng giá trị.

Với 40.000 lệnh:
- List: 40.000 × 8 = 320.000 bytes ≈ 312.5 KiB
- Node: 40.000 × 136 = 5.440.000 bytes ≈ 5312.5 KiB
- Chênh lệch: khoảng 5000 KiB (≈ 4.9 MiB)

## 5. Kết luận

Danh sách liên kết đơn có `head`, `tail`, `size` giúp Agribank xử lý lệnh chờ nhanh hơn đáng kể khi hàng chờ dài:
- Lấy lệnh đầu tiên: O(1) thay vì O(n) như `pop(0)`.
- Xử lý hết n lệnh: O(n) thay vì O(n²).

Nhược độ là mỗi node tốn nhiều bộ nhớ hơn (136 byte vs 8 byte), khoảng 5000 KiB hơn với 40.000 lệnh. Tuy nhiên, với mạng lưới ngân hàng, số lệnh chờ cuối ngày thường không quá hàng trăm nghìn, nên chi phí bộ nhớ là chấp nhận được so với lợi ích về thời gian xử lý.
