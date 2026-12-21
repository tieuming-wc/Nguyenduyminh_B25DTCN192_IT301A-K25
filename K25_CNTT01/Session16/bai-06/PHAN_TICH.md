# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output của từng chức năng

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | — | In "SKU xqty, SKU xqty, ..." | — |
| 2. Thêm sản phẩm | `text`: str ("SKU xSỐ") | In "Giỏ có SKU xqty." | "Dòng sản phẩm sai dạng: <dòng>" / "Mỗi sản phẩm tối đa 50 cái: <SKU>" |
| 3. Bỏ sản phẩm | `sku_text`: str | In "Đã bỏ N sản phẩm." | "Giỏ không có <SKU>" |
| 4. Dán nhiều dòng | `pasted`: str (cách nhau dấu chấm phẩy) | In "Đã gộp N dòng. Giỏ có M sản phẩm." | "Dòng sản phẩm sai dạng: <dòng>" / "Mỗi sản phẩm tối đa 50 cái: <SKU>" |
| 5. Đo bộ nhớ | `sizes`: tuple of int | In bảng n | list | set | dict | — |
| 6. Thoát | — | In "Đã lưu giỏ hàng. Tạm biệt!" | — |

### Các bẫy dữ liệu (Edge Cases)

| Bẫy | Mô tả | Xử lý |
|---|---|---|
| Bẫy 1 | Trùng viết khác kiểu (`srm0101 x3` cộng vào `SRM0101`) | `parse_line` chuẩn hóa SKU về in hoa; dict giữ nguyên vị trí khóa đầu tiên |
| Bẫy 2 | Vượt 50 (tổng > 50) | Từ chối, số lượng cũ giữ nguyên; thông báo "Mỗi sản phẩm tối đa 50 cái: <SKU>" |
| Bẫy 3 | Dán có dòng lỗi | Kiểm tra tất cả dòng trước khi thêm; có lỗi → giỏ không đổi |
| Bẫy 4 | Dòng sai dạng | Thiếu x, SKU quá ngắn/dài, ký tự lạ, số lượng 0/51/thập phân, dòng rỗng → "Dòng sản phẩm sai dạng: <dòng>" |
| Bẫy 5 | Giỏ sỉ (100.000 lần thêm, 20.000 sản phẩm, 2 giây) | Tra cứu và gộp qua dict O(1) mỗi lần |

## 2. Luồng chương trình (mã giả)

```
main():
    cart = {"SRM0101": 2, "TONER22": 1}
    lặp vô hạn:
        in menu chính
        chọn = input("Chọn chức năng (1-6): ")

        nếu chọn == "1":        # Xem giỏ
            in format_cart(cart)   # "SKU xqty, SKU xqty, ..."

        nếu chọn == "2":        # Thêm sản phẩm
            text = input("Sản phẩm: ")
            thử add_item(cart, text) → (sku, new_qty):
                in "Giỏ có {sku} x{new_qty}."
            trừ ValueError as e:
                in "Lỗi: {e}"
                quay lại đầu vòng lặp

        nếu chọn == "3":        # Bỏ sản phẩm
            sku_text = input("Mã sản phẩm: ")
            thử remove_item(cart, sku_text) → qty:
                in "Đã bỏ {qty} sản phẩm."
            trừ ValueError as e:
                in "Lỗi: {e}"
                quay lại đầu vòng lặp

        nếu chọn == "4":        # Dán nhiều dòng
            pasted = input("Dán dòng: ")
            thử merge_lines(cart, pasted) → count:
                in "Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm."
            trừ ValueError as e:
                in "Lỗi: {e}"
                quay lại đầu vòng lặp

        nếu chọn == "5":        # Đo bộ nhớ
            rows = memory_report((1000, 10000, 100000))
            in "n | list (byte) | set (byte) | dict (byte)"
            for mỗi (n, ls, ss, ds) in rows:
                in "{n} | {ls} | {ss} | {ds}"

        nếu chọn == "6":        # Thoát
            in "Đã lưu giỏ hàng. Tạm biệt!"
            thoát chương trình

        khác:
            in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
            quay lại đầu vòng lặp
```

Hàm nghiệp vụ (`gio_hang.py`) không gọi `input()` / `print()`; tất cả I/O tập trung trong `main()`.

## 3. Số đo bộ nhớ trên máy này (Python 3.14)

| n | list (byte) | set (byte) | dict (byte) | set/list | dict/list |
|---|---|---|---|---|---|
| 1,000 | 8,856 | 32,984 | 26,032 | 3.72× | 2.94× |
| 10,000 | 85,176 | 524,504 | 207,616 | 6.16× | 2.44× |
| 100,000 | 800,984 | 4,194,520 | 3,844,864 | 5.24× | 4.80× |

## 4. Dict so với list các cặp

**Cách cũ (list các cặp `[SKU, qty]`):** Mỗi lần thêm sản phẩm phải duyệt toàn bộ list để tìm SKU trùng → O(n) với n = số sản phẩm trong giỏ. Với giỏ sỉ 20.000 sản phẩm, 100.000 lần thêm → O(2 × 10⁹) phép so sánh, mất vài giây.

**Cách mới (dict SKU → qty):** Tra cứu SKU trong dict là O(1) trung bình. Gộp sản phẩm trùng chỉ cần kiểm tra `sku in cart` và cập nhật `cart[sku]` → O(1) mỗi lần. 100.000 lần thêm → O(10⁵), hoàn thành trong 2 giây. Dict trong Python 3.7+ giữ thứ tự chèn khóa, nên thứ tự thêm lần đầu được bảo toàn tự nhiên.

**So sánh Big-O mỗi lần thêm:**
| Cách | Tra cứu trùng | Cập nhật/Thêm | Tổng cộng |
|---|---|---|---|
| List các cặp | O(n) | O(1) (append) hoặc O(n) (cập nhật) | O(n) |
| Dict | O(1) | O(1) | O(1) |

## 5. Đánh đổi bộ nhớ và tốc độ

Set tốn bộ nhớ gấp **3.7–6.2 lần** so với list, dict tốn gấp **2.4–4.8 lần**. Việc đổi bộ nhớ lấy tốc độ ở đây **hoàn toàn đáng giá** vì:

1. **Tốc độ:** O(1) thay vì O(n) mỗi lần thêm → với 100.000 lần thêm và 20.000 sản phẩm, tiết kiệm hàng tỷ phép so sánh, giảm từ vài giây xuống dưới 2 giây.
2. **Bộ nhớ là tài nguyên rẻ:** Với 100.000 SKU, dict tốn ~3.8 MB,相比之下 với RAM hiện đại (thường 8–32 GB) là không đáng kể.
3. **Độ phức tạp code:** Dict gộp trùng và giữ thứ tự trong một cấu trúc, đơn giản hơn nhiều so với việc đồng bộ list và set riêng biệt.

Tóm lại: việc sử dụng dict thay vì list các cặp là quyết định thiết kế đúng đắn cho kịch bản giỏ hàng sỉ.
