# Phân tích và thiết kế: lượt dùng mã khuyến mãi

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_code` | `code`: `str`, `max_uses`: `int` | `"Đã thêm mã <MÃ> (<n> lượt)"` | Trùng mã (kể cả viết thường/thừa cách): `"Mã đã tồn tại: <MÃ>"`; `max_uses < 1`: `"Số lượt không hợp lệ: <n>"` |
| `use` | `customer`: `str`, `code`: `str` | `"Áp dụng <MÃ> cho <KH> (còn <n> lượt)"` | Không có mã: `"Mã không tồn tại: <MÃ>"`; đã dùng: `"<KH> đã dùng mã <MÃ>"`; hết lượt: `"Mã <MÃ> đã hết lượt"` |
| `remaining` | `code`: `str` | `int` (số lượt còn lại `>= 0`) | Mã không tồn tại: `-1` |

## 2. Chạy tay use của kịch bản

Ban đầu: `XANH50` còn `2` lượt, tập đã dùng `{}`.

| Lệnh | Lượt còn lại XANH50 | Các cặp (khách, mã) đã dùng | Thông báo |
|---|---|---|---|
| `use("KH001", "XANH50")` | 1 | `{('KH001', 'XANH50')}` | `Áp dụng XANH50 cho KH001 (còn 1 lượt)` |
| `use("kh001", " xanh50")` | 1 | `{('KH001', 'XANH50')}` | `KH001 đã dùng mã XANH50` |
| `use("KH002", "XANH50")` | 0 | `{('KH001', 'XANH50'), ('KH002', 'XANH50')}` | `Áp dụng XANH50 cho KH002 (còn 0 lượt)` |
| `use("KH003", "XANH50")` | 0 | `{('KH001', 'XANH50'), ('KH002', 'XANH50')}` | `Mã XANH50 đã hết lượt` |
| `use("KH003", "TET2026")` | 0 | `{('KH001', 'XANH50'), ('KH002', 'XANH50')}` | `Mã không tồn tại: TET2026` |
| `remaining("XANH50"), remaining("TET2026")` | 0 | `{('KH001', 'XANH50'), ('KH002', 'XANH50')}` | `Còn lại: 0 -1` |

## 3. Thiết kế dữ liệu, khóa tuple

- Lưu `self._remaining`: `dict` ánh xạ `mã -> lượt còn lại` để tra cứu/cập nhật trong $O(1)$ trung bình.
- Lưu `self._used`: `set` chứa các cặp `(khách, mã)` đã dùng để kiểm tra trùng trong $O(1)$ trung bình.
- Cặp `(khách, mã)` dùng **tuple** vì tuple bất biến (hashable), có thể làm phần tử của `set`, còn `list` thì không hash được.

## 4. Thứ tự kiểm tra

- Thứ tự bắt buộc: `mã tồn tại` -> `khách đã dùng` -> `mã còn lượt`.
- Nếu đổi thứ tự `hết lượt` lên trước `đã dùng`: khi `XANH50` đã hết lượt (sau khi `KH001` và `KH002` dùng hết), nếu `KH001` gọi lại `use("KH001", "XANH50")` sẽ báo `"Mã XANH50 đã hết lượt"` thay vì đúng lý do `"KH001 đã dùng mã XANH50"`.

**Kịch bản riêng**: thêm mã `TET20` (2 lượt), lần lượt `KH01`, `KH01`, `KH02`, `KH03` gọi `use`:
- Dự đoán & kết quả chạy thật khớp 100%:
  1. `KH01`: `Áp dụng TET20 cho KH01 (còn 1 lượt)`
  2. `KH01`: `KH01 đã dùng mã TET20`
  3. `KH02`: `Áp dụng TET20 cho KH02 (còn 0 lượt)`
  4. `KH03`: `Mã TET20 đã hết lượt`

## 5. Chi phí nếu dùng list

Nếu lưu khách đã dùng của mỗi mã bằng `list`: với $100.000$ yêu cầu của $80.000$ khách cho 1 mã $60.000$ lượt, danh sách có tới $60.000$ phần tử; mỗi lần kiểm tra `in list` duyệt tuyến tính hàng chục nghìn phần tử, tổng số phép so sánh lên tới khoảng $\frac{60000 \times 59999}{2} + 40000 \times 60000 \approx 4,2 \times 10^9$ phép so sánh.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `add_code("XANH50", 2)` -> `add_code(" xanh50 ", 5)` | `"Mã đã tồn tại: XANH50"` | `"Mã đã tồn tại: XANH50"` |
| `add_code("SANBAY", 0)` | `"Số lượt không hợp lệ: 0"` | `"Số lượt không hợp lệ: 0"` |
| `use("kh001 ", " xanh50")` sau khi `KH001` đã dùng `XANH50` | `"KH001 đã dùng mã XANH50"` | `"KH001 đã dùng mã XANH50"` |
| `use("KH001", "MAKHAC")` (cùng khách dùng mã khác) | `"Áp dụng MAKHAC cho KH001 ..."` | `"Áp dụng MAKHAC cho KH001 ..."` |
| `use("KH003", "XANH50")` khi lượt về `0` | `"Mã XANH50 đã hết lượt"` | `"Mã XANH50 đã hết lượt"` |
| `100.000` lượt của `80.000` khách, mã `60.000` lượt | `60.000` lượt áp dụng, `< 2s` | Đạt (trong `0.10s` tổng cả 6 test) |

## 7. Độ phức tạp

Gọi $M$ là số mã khuyến mãi, $U$ là tổng số cặp `(khách, mã)` đã dùng thành công.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `add_code` | O(1) trung bình (tra cứu/chèn `dict`) | O(M) tổng thể lưu `dict` |
| `use` | O(1) trung bình (tra cứu `dict` và `set`) | O(U) tổng thể lưu `set` |
| `remaining` | O(1) trung bình (tra cứu `dict`) | O(1) cho mỗi lần gọi |
