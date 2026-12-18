# Phân tích lỗi: làm sạch mã khuyến mãi

## 1. Chạy tay kịch bản (mã hiện tại)

Đợt ví dụ: `["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]`.

| Mã đầu vào | Sau chuẩn hóa (`strip()`) | Kết quả mã hiện tại |
|---|---|---|
| `"XANH50"` | `"XANH50"` | Đưa vào `set` |
| `" xanhtet "` | `"xanhtet"` | Đưa vào `set` (sai: chưa in hoa) |
| `"GIAM20"` | `"GIAM20"` | Đưa vào `set` |
| `""` | `""` | Đưa vào `set` (sai: còn mã rỗng) |
| `"XANH50"` | `"XANH50"` | Bỏ trùng |
| `"Giam20 "` | `"Giam20"` | Đưa vào `set` (sai: trùng `GIAM20` do khác hoa thường) |
| `"SANBAY"` | `"SANBAY"` | Đưa vào `set` |
| `"   "` | `""` | Bỏ trùng với `""` |

Kết quả tập hợp: `{'', 'xanhtet', 'XANH50', 'GIAM20', 'Giam20', 'SANBAY'}`. Sai đặc tả: còn mã rỗng `''`, chưa in hoa (`xanhtet`, `Giam20`), trùng `GIAM20`/`Giam20`, mất thứ tự gốc.

## 2. Thứ tự của set giữa các lần chạy

Thứ tự **không giống nhau** giữa các lần chạy Python mới. Lý do: Python ngẫu nhiên hóa seed của hàm `hash()` cho chuỗi (`PYTHONHASHSEED`) ở mỗi tiến trình để chống tấn công hash collision, nên vị trí phần tử trong bảng băm `set` thay đổi theo từng lần chạy.

## 3. Thiết kế set đã gặp + list kết quả (chạy tay)

Duyệt từng mã: `norm = code.strip().upper()`, nếu `norm` khác rỗng và `norm not in seen` thì thêm vào `seen` và `result`.

| Mã đầu vào | `norm` | `seen` sau bước | `result` sau bước |
|---|---|---|---|
| `"XANH50"` | `"XANH50"` | `{"XANH50"}` | `["XANH50"]` |
| `" xanhtet "` | `"XANHTET"` | `{"XANH50", "XANHTET"}` | `["XANH50", "XANHTET"]` |
| `"GIAM20"` | `"GIAM20"` | `{"XANH50", "XANHTET", "GIAM20"}` | `["XANH50", "XANHTET", "GIAM20"]` |
| `""` | `""` | (bỏ qua) | `["XANH50", "XANHTET", "GIAM20"]` |
| `"XANH50"` | `"XANH50"` | (bỏ qua) | `["XANH50", "XANHTET", "GIAM20"]` |
| `"Giam20 "` | `"GIAM20"` | (bỏ qua) | `["XANH50", "XANHTET", "GIAM20"]` |
| `"SANBAY"` | `"SANBAY"` | `{"XANH50", "XANHTET", "GIAM20", "SANBAY"}` | `["XANH50", "XANHTET", "GIAM20", "SANBAY"]` |
| `"   "` | `""` | (bỏ qua) | `["XANH50", "XANHTET", "GIAM20", "SANBAY"]` |

## 4. Chi phí của new_codes

- Mã hiện tại: `old` là `list` độ dài $m$, nên mỗi lần `code not in old` duyệt tuyến tính tốn tới $m$ bước; với $n$ mã mới, cả hàm tốn **$O(n \times m)$**.
- Sau khi đổi `old = set(clean_codes(existing))`: mỗi tra cứu `code not in old` trung bình là $O(1)$, nên cả hàm là **$O(n + m)$** trung bình.

## 5. Số đo khi kích thước gấp đôi

| m = n | Bản cũ (giây) | Sau khi sửa (giây) |
|---|---|---|
| 5.000 | 0.1654 | 0.00199 |
| 10.000 | 0.5589 (x3.4) | 0.00313 (x1.6) |
| 20.000 | 2.9133 (x5.2) | 0.00876 (x2.8) |

Khi kích thước gấp đôi, bản cũ tăng khoảng **3.4 – 5.2 lần** (gần $O(n^2)$), bản sửa tăng khoảng **1.6 – 2.8 lần** (tuyến tính $O(n + m)$).

## 6. Vì sao không sắp xếp

Sắp xếp theo bảng chữ cái sẽ làm mất thứ tự xuất hiện ban đầu do phòng ban chọn để hiển thị trên ứng dụng (ví dụ `"XANH50"` bị đẩy xuống sau `"GIAM20"`, `"SANBAY"`).

## 7. Bộ nhớ phụ

- `clean_codes`: **$O(n)$** (lưu `seen` và `result` tối đa $n$ mã).
- `new_codes`: **$O(n + m)$** (lưu `old` kích thước tối đa $m$ và danh sách kết quả tối đa $n$).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `clean_codes([])` | `[]` | `[]` |
| `clean_codes(["", "   ", "\t"])` | `[]` | `[]` |
| `clean_codes(["GIAM20", "giam20 ", " Giam20"])` | `["GIAM20"]` | `["GIAM20"]` |
| `new_codes(["GIAM20"], ["giam20 ", "MUAXUAN"])` | `["MUAXUAN"]` | `["MUAXUAN"]` |
| `new_codes(["A", "B"], ["b", " a "])` | `[]` | `[]` |
