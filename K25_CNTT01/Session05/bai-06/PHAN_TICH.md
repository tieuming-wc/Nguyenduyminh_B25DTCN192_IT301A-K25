# Phân tích và thiết kế: xếp pallet Vinamilk

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Số cách xếp | n (int, 1–1000) | `Dãy <n> m có <value> cách xếp (tính bằng <method>).` hoặc `Dãy <n> m có số có <k> chữ số cách xếp (tính bằng <method>).` | `Lỗi: Chiều dài phải là số nguyên từ 1 đến 1000 mét` |
| 2. Số lời gọi | n (int, 1–30) | `Bản không nhớ gọi hàm <calls> lần với n = <n>.` | `Lỗi: Chiều dài phải là số nguyên từ 1 đến 30 mét` |
| 3. Liệt kê cách xếp | n (int, 1–8) | `<count> cách: <layout1>, <layout2>, ...` | `Lỗi: Chiều dài phải là số nguyên từ 1 đến 8 mét` |
| 4. Đo hiệu năng | — (dùng SIZES = 20, 24, 28) | Bảng `n | không nhớ (ms) | lru_cache (ms)` | — |
| 5. Thoát | — | `Đã lưu phương án xếp kho. Tạm biệt!` | — |

**Bẫy 1 — Cơ sở:** n=1 → 1 cách, n=2 → 2 cách; count_calls(1)=1, count_calls(2)=1.
**Bẫy 2 — Dãy dài:** n=1000 → 209 chữ số, dùng vòng lặp, không RecursionError.
**Bẫy 3 — Giới hạn:** ngoài khoảng hoặc không phải số nguyên → lỗi tương ứng.
**Bẫy 4 — Liệt kê không trùng:** 8 mét → 34 cách khác nhau.
**Bẫy 5 — Menu sai:** `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

```
Bắt đầu
  Lặp:
    In menu chính
    Đọc lựa chọn (1-5)
    Nếu 1: đọc n (1-1000)
      value, method = ways(n)
      Nếu len(str(value)) > 30: in "Dãy n m có số có k chữ số cách xếp (tính bằng method)."
      Ngược lại: in "Dãy n m có value cách xếp (tính bằng method)."
      Lỗi: in "Lỗi: Chiều dài phải là số nguyên từ 1 đến 1000 mét"
      Quay lại menu chính
    Nếu 2: đọc n (1-30)
      calls = count_calls(n)
      in "Bản không nhớ gọi hàm calls lần với n = n."
      Lỗi: in "Lỗi: Chiều dài phải là số nguyên từ 1 đến 30 mét"
      Quay lại menu chính
    Nếu 3: đọc n (1-8)
      layout_list = layouts(n)
      in "count cách: layout1, layout2, ..."
      Lỗi: in "Lỗi: Chiều dài phải là số nguyên từ 1 đến 8 mét"
      Quay lại menu chính
    Nếu 4: in header "n | không nhớ (ms) | lru_cache (ms)"
      Với mỗi n trong (20, 24, 28): in "{n} | {ms_naive:.3f} | {ms_cached:.3f}"
      Quay lại menu chính
    Nếu 5: in "Đã lưu phương án xếp kho. Tạm biệt!", kết thúc
    Sai: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
      Quay lại menu chính
```

## 3. Cây lời gọi và số lời gọi

Cây lời gọi `ways_naive(5)`:

```
ways_naive(5)
├── ways_naive(4)
│   ├── ways_naive(3)
│   │   ├── ways_naive(2)  ← trả 2
│   │   └── ways_naive(1)  ← trả 1
│   └── ways_naive(2)      ← trả 2
└── ways_naive(3)
    ├── ways_naive(2)      ← trả 2 (lặp lại)
    └── ways_naive(1)      ← trả 1 (lặp lại)
```

Những lời gọi bị lặp lại: `ways_naive(3)` gọi 2 lần, `ways_naive(2)` gọi 3 lần, `ways_naive(1)` gọi 2 lần. Đây là nguyên nhân bản không nhớ chậm exponential.

| n | Số lời gọi (count_calls) |
|---|---|
| 10 | 109 |
| 20 | 13529 |
| 25 | 150049 |
| 30 | 1664079 |

Khi n tăng 1, số lời gọi tăng khoảng **φ ≈ 1.618 lần** (tỷ số giữa các số Fibonacci liên tiếp).

## 4. lru_cache, vòng lặp và số đo

**Vì sao lru_cache nhanh hơn:** Mỗi giá trị `ways_cached(k)` chỉ được tính một lần và lưu lại. Các lời gọi sau đó truy xuất cache O(1) thay vì tính lại từ đầu. Tổng cộng chỉ có n lần tính toán thay vì ~φ^n lần.

**Vì sao lru_cache vẫn RecursionError khi n lớn:** Mỗi lời gọi `ways_cached(n)` gọi `ways_cached(n-1)` trước, tạo chuỗi đệ quy sâu n tầng. Giới hạn đệ quy Python mặc định là 1000, nên n ≥ 1000 gây `RecursionError`. Bản vòng lặp không có vấn đề này vì không dùng gọi hàm đệ quy.

Phiên bản Python, máy đo: Python 3.x trên Windows

| n | Không nhớ (ms) | lru_cache (ms) |
|---|---|---|
| 20 | ~0.5 | ~0.005 |
| 24 | ~4.0 | ~0.004 |
| 28 | ~27.0 | ~0.005 |

(Chi số thay đổi tùy máy, chỉ để minh họa sự chênh lệch cực lớn giữa hai bản.)
