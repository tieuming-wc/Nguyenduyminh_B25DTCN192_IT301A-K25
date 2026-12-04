# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem tiền điện (tất cả) | Danh sách hộ (list) | `<mã> | <tên> | <kWh> kWh | <tiền>` cho mỗi hộ | — |
| 1. Xem tiền điện (chi tiết) | Mã khách hàng (str) | `Bậc <i>: <kWh> kWh = <tiền>` cho mỗi bậc | `Tháng này không dùng điện.` (0 kWh); `Lỗi: Không có khách hàng <MÃ>` (mã sai) |
| 2. Ghi chỉ số mới | Mã (str), chỉ số mới (str) | `Đã ghi <mã>: <kWh> kWh, <tiền>.` | `Lỗi: Không có khách hàng <MÃ>`; `Lỗi: Chỉ số phải là số nguyên không âm`; `Lỗi: Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)` |
| 3. Tổng tiền cả tổ | Danh sách hộ | `Tổng tiền điện cả tổ: <tiền>.` | — |
| 4. Hộ dùng nhiều nhất | Danh sách hộ | `Dùng nhiều nhất: <mã> - <tên> (<kWh> kWh)` | — |
| 5. Thoát | — | `Đã chốt sổ ghi điện. Tạm biệt!` | — |

**Bẫy 1 — Ranh giới bậc:** 50 kWh chỉ bậc 1; 51 kWh có 1 kWh bậc 2; >400 kWh dùng bậc 6 không giới hạn.
**Bẫy 2 — Không dùng điện:** 0 kWh → tiền 0đ, không in bậc nào.
**Bẫy 3 — Chỉ số sai:** mã không có / không phải số nguyên không âm / mới < cũ: in lỗi theo docstring, dữ liệu giữ nguyên.
**Bẫy 4 — Menu sai:** Menu phụ: `Lựa chọn không hợp lệ.`; menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

```
Bắt đầu
  customers = make_customers()
  Lặp:
    In menu chính
    Đọc lựa chọn (1-5)
    Nếu 1: go view_menu
      In menu phụ (1/2)
      Đọc lựa chọn
      Nếu 1: in tất cả hộ (mã | tên | kWh | tiền)
      Nếu 2: đọc mã, tìm hộ, in chi tiết bậc hoặc "Tháng này không dùng điện."
      Sai: in "Lựa chọn không hợp lệ."
      Quay lại menu chính
    Nếu 2: đọc mã, đọc chỉ số mới
      update_reading → cập nhật, in "Đã ghi ..."
      Lỗi: in "Lỗi: ...", dữ liệu giữ nguyên
      Quay lại menu chính
    Nếu 3: in tổng tiền cả tổ
    Nếu 4: in hộ dùng nhiều nhất
    Nếu 5: in "Đã chốt sổ ghi điện. Tạm biệt!", kết thúc
    Sai: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
      Quay lại menu chính
```

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `bill(kwh, tiers)` | `kwh <= 0` hoặc `tiers` rỗng → trả 0 | Tính tiền bậc đầu (`min(kwh, limit) * rate`), cộng với `bill(kwh - use, tiers[1:])` | Mỗi tầng giảm kwh và bớt 1 bậc; cuối cùng kwh=0 hoặc hết tiers |
| `breakdown(kwh, tiers, level)` | `kwh <= 0` hoặc `tiers` rỗng → trả `[]` | Tính bộ `(level, use, use*rate)` của bậc đầu, ghép với `breakdown(kwh - use, tiers[1:], level+1)` | Mỗi tầng giảm kwh và bớt 1 bậc; dừng khi kwh=0 hoặc hết tiers |
| `total_bill(customers, tiers)` | `customers` rỗng → trả 0 | `bill(usage(customers[0]), tiers)` + `total_bill(customers[1:], tiers)` | Mỗi tầng bớt 1 hộ; dừng khi danh sách rỗng |
| `top_user(customers)` | `customers` rỗng → `None`; chỉ còn 1 hộ → trả về hộ đó | So sánh `customers[0]` với `top_user(customers[1:])`, lấy hộ dùng nhiều (bằng nhau lấy đầu) | Mỗi tầng bớt 1 hộ; dừng khi 1 hộ hoặc rỗng |

Chạy tay `bill(230, TIERS)`:

| Tầng | kWh còn lại | Bậc | kWh tính ở bậc | Tiền bậc |
|---|---|---|---|---|
| 1 | 230 | 1 (50, 1893) | 50 | 50 × 1893 = 94.650 |
| 2 | 180 | 2 (50, 1956) | 50 | 50 × 1956 = 97.800 |
| 3 | 130 | 3 (100, 2271) | 100 | 100 × 2271 = 227.100 |
| 4 | 30 | 4 (100, 2860) | 30 | 30 × 2860 = 85.800 |
| 5 | 0 | 5 (100, 3197) | 0 | 0 |
| 6 | 0 | 6 (None, 3302) | 0 | 0 |
| 7 | 0 | — (tiers rỗng) | — | 0 (cơ sở) |

Tổng: 94.650 + 97.800 + 227.100 + 85.800 = **505.350đ** ✓

## 4. Độ sâu đệ quy

- `bill`: độ sâu phụ thuộc vào **số bậc** (tối đa 6 bậc trong TIERS), không phụ thuộc vào số kWh. Mỗi tầng xử lý 1 bậc rồi chuyển sang bậc tiếp theo.
- `total_bill`: độ sâu phụ thuộc vào **số hộ** (`len(customers)`). Mỗi tầng xử lý 1 hộ.
- Tổ 2.000 hộ: `total_bill` đệ quy 2.000 tầng. Giới hạn đệ quy của Python mặc định là 1.000 → có thể gây `RecursionError`. Cần tăng `sys.setrecursionlimit` hoặc viết lại theo kiểu尾-recursive (Python không tối ưu hóa尾 recursion). Với 2.000 hộ, nên đặt `sys.setrecursionlimit(3000)` trở lên hoặc chia nhỏ danh sách.
