# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem màn hình | board (Board) | Mỗi đơn: `<mã> | <món>`; sau đó `Đang hiện <k>/6 đơn` | Màn hình rỗng: chỉ in dòng đếm |
| 2. Thêm đơn | tên món (str) từ `input("Món: ")` | `Đã thêm <mã>: <tên món>.`; nếu đẩy đơn cũ: `<mã cũ> rời màn hình.` | `Lỗi: Tên món phải có từ 1 đến 40 ký tự` |
| 3. Làm xong đơn | mã đơn (str) từ `input("Mã: ")` | `Đã xong <mã>: <tên món>.` | `Lỗi: Đơn <MÃ> không có trên màn hình` |
| 4. Đo ba cách | — (chạy tự động) | Bảng: `n | del items[0] (ms) | cắt lát (ms) | deque (ms)` | — |
| 5. Thoát | — | `Bếp đóng ca. Tạm biệt!` | — |
| Menu sai | lựa chọn (str) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
BẮT ĐẦU
board = make_board()  # 5 đơn có sẵn (JB001..JB005)

LẶP:
    In menu chính (show_menu)
    choice = nhập "Chọn chức năng (1-5): "

    Nếu choice == "1":
        Với mỗi đơn (code, mon) trong board.orders: in "<code> | <mon>"
        in "Đang hiện <len(board.orders)>/6 đơn"

    Nếu choice == "2":
        mon = nhập "Món: "
        THỬ:
            (don_moi, don_cu) = add_order(board, mon)
            in "Đã thêm <don_moi.code>: <don_moi.mon>."
            Nếu don_cu không None: in "<don_cu.code> rời màn hình."
        BẮT ValueError as e: in "Lỗi: " + str(e)

    Nếu choice == "3":
        ma = nhập "Mã: "
        THỬ:
            don = finish(board, ma)
            in "Đã xong <don.code>: <don.mon>."
        BẮT ValueError as e: in "Lỗi: " + str(e)

    Nếu choice == "4":
        rows = bench_window((1000, 2000, 4000))
        in "n | del items[0] (ms) | cắt lát (ms) | deque (ms)"
        Với mỗi (n, t_del, t_slice, t_deque): in "<n> | <t_del>.1f | <t_slice>.1f | <t_deque>.1f"

    Nếu choice == "5":
        in "Bếp đóng ca. Tạm biệt!"
        KẾT THÚC

    Ngược lại:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| del items[0] | O(N) — dời phần tử sau phần tử xóa | O(N·m) |
| cắt lát (items[-n:]) | O(N) — tạo list mới, sao chép N phần tử | O(N·m) |
| deque(maxlen) | O(1) — append/pop từ hai đầu | O(m) |

Phiên bản Python, máy đo:

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 4.8 | 27.8 | 0.4 |
| 2.000 | 8.1 | 68.0 | 0.6 |
| 4.000 | 15.0 | 112.4 | 0.5 |

## 4. finish và kết luận

`finish` dùng `deque.remove(value)` để xóa đơn. Với màn hình chỉ 6 đơn, `remove` chạy O(6) = O(1) hiệu quả, chấp nhận được hoàn toàn.

Nếu N là 100.000: `remove` trên deque vẫn O(N) vì deque không hỗ trợ truy cập chỉ mục nhanh (phải duyệt từ đầu hoặc cuối tùy vị trí gần hơn). Với 100.000 phần tử, mỗi lần `finish` tốn O(N) — không ideal. Trong trường hợp này nên dùng cấu trúc tra cứu O(1) (ví dụ dict ánh xạ mã đơn → nút trong liên kết đôi) hoặc giữ deque chỉ để duyệt thứ tự, dùng dict để tìm vị trí đơn cần xóa.

Kết luận cho Jollibee: Với màn hình cố định 6 đơn, `deque(maxlen=6)` là lựa chọn tối ưu — thêm đơn O(1), xóa hoàn thành O(6) chấp nhận được, code ngắn gọn và tự xử lý vượt quá kích thước.
