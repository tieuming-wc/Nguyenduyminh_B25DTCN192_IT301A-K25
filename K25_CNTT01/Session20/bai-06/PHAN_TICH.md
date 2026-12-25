# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output của từng chức năng

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|-----------|---------------------|--------------------------|-------------------------|
| 1. Xem danh sách ưu tiên | — | `i. Mã Tên | Hạng | Điểm điểm | Giờ` (theo thứ tự ưu tiên) | — |
| 2. Thêm hành khách chờ | code, name, tier_text, points_text, time_text | `Đã thêm <mã>` | `Lỗi: Mã hành khách phải có dạng VN và 4 chữ số`<br>`Lỗi: Hành khách đã trong danh sách chờ: <mã>`<br>`Lỗi: Tên hành khách không được để trống`<br>`Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`<br>`Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000`<br>`Lỗi: Giờ check-in phải có dạng HH:MM` |
| 3. Cấp ghế Thương gia | seats_text | `Được nâng hạng:` + danh sách được cấp + `Còn <n> hành khách chờ` | `Lỗi: Số ghế phải từ 1 đến <n>`<br>`Lỗi: Danh sách chờ đang trống` |
| 4. Thoát | — | `Tạm biệt!` | — |

### Các bẫy dữ liệu
- **Bẫy 1 (hạng là chữ):** So sánh tên hạng như chuỗi cho thứ tự sai ("Bạc" > "Bạch kim"); phải tra số thứ tự qua TIER_RANK.
- **Bẫy 2 (bằng nhau nhiều tầng):** Cùng hạng, cùng điểm → check-in sớm trước; cùng cả giờ → mã nhỏ trước.
- **Bẫy 3 (không đảo tiêu chí tăng dần):** Không dùng `reverse=True`; chỉ đổi dấu điểm (`-points`) để giảm dần.
- **Bẫy 4 (cấp ghế):** Số ghế sai, danh sách trống; người còn lại giữ thứ tự đăng ký; priority_list không sửa waitlist gốc.
- **Bẫy 5 (chuyến lớn):** 30.000 hành khách trong 2 giây; không dùng `list.sort()`.

---

## 2. Luồng chương trình (mã giả)

```
HÀM main():
    waitlist ← make_waitlist()
    LẶP vĩnh viễn:
        in menu chính
        choice ← đọc từ bàn phím
        CHOÍC choice:
            "1": prio ← priority_list(waitlist); show_rows(prio)
            "2": code ← đọc; name ← đọc; tier_text ← đọc; points_text ← đọc; time_text ← đọc
                 THỬ: code_result ← add_passenger(waitlist, code, name, tier_text, points_text, time_text)
                      in "Đã thêm", code_result
                 BẮT ValueError là e: in "Lỗi:", e
            "3": seats_text ← đọc
                 THỬ: upgraded ← upgrade(waitlist, seats_text)
                      in "Được nâng hạng:"; show_rows(upgraded)
                      in "Còn", len(waitlist), "hành khách chờ"
                 BẮT ValueError là e: in "Lỗi:", e
            "4": in "Tạm biệt!"; NGẮT
            KHÁC: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

---

## 3. Khóa tuple của `priority_list` và cách Python so từng phần

Khóa tuple: `(TIER_RANK[tier], -points, time, code)`

Python so sánh tuple phần tử theo phần tử, từ trái sang phải:
1. `TIER_RANK[tier]`: số nguyên 0-4 (Bạch kim=0, ..., Thường=4). Nhỏ hơn = ưu tiên cao hơn. → Hạng thẻ cao trước.
2. `-points`: số nguyên âm. Càng lớn điểm thì `-points` càng nhỏ (âm hơn) = xếp trước. → Điểm cao trước.
3. `time`: chuỗi "HH:MM". So sánh lexicographically = theo thứ tự thời gian. Sớm hơn = nhỏ hơn = xếp trước. → Check-in sớm trước.
4. `code`: chuỗi "VNxxxx". So sánh lexicographically. Mã nhỏ hơn = xếp trước. → Mã nhỏ trước.

### Chạy tay trên 7 hành khách mẫu

| Mã | Tên | Hạng | TIER_RANK | Điểm | -points | Giờ | Code | Vị trí |
|----|-----|------|-----------|------|---------|-----|------|--------|
| VN1003 | Chi | Bạch kim | 0 | 150000 | -150000 | 07:20 | VN1003 | 1 |
| VN1007 | Khánh | Vàng | 1 | 120000 | -120000 | 07:05 | VN1007 | 2 |
| VN1004 | Dũng | Vàng | 1 | 88000 | -88000 | 06:30 | VN1004 | 3 |
| VN1002 | Bình | Vàng | 1 | 88000 | -88000 | 06:55 | VN1002 | 4 |
| VN1005 | Giang | Titan | 2 | 61000 | -61000 | 06:10 | VN1005 | 5 |
| VN1001 | An | Bạc | 3 | 52000 | -52000 | 06:40 | VN1001 | 6 |
| VN1006 | Hà | Thường | 4 | 0 | 0 | 06:05 | VN1006 | 7 |

Kết quả: `[VN1003, VN1007, VN1004, VN1002, VN1005, VN1001, VN1006]`

VN1004 và VN1002 cùng Vàng (rank 1), cùng 88000 điểm: check-in 06:30 < 06:55 nên VN1004 trước. ✓

---

## 4. Hai cách làm sai và kết quả sai

### Cách sai 1: So sánh tên hạng thẻ như chuỗi
Nếu dùng `tier` (chuỗi) thay vì `TIER_RANK[tier]`:
- "Bạc" > "Bạch kim" theo thứ tự bảng chữ cái Unicode (vì "á" > "ậ" hoặc do mã ký tự)
- "Thường" > "Vàng" vì "T" > "V" theo mã Unicode
- Kết quả sai: Bạc đứng trước Bạch kim, Thường đứng trước Vàng — ngược với yêu cầu.

Ví dụ: Bạc (rank đúng = 3) nhưng theo chuỗi "Bạc" < "Bạch kim" → Bạc xếp trước Bạch kim — SAI.

### Cách sai 2: Dùng khóa `(tier, points, time, code)` với `reverse=True`
Nếu dùng `reverse=True` trên toàn bộ tuple:
- Hạng thẻ: ngược (Thường trước Bạch kim) — SAI
- Điểm: giảm dần — đúng (do reverse)
- Giờ: muộn hơn trước — SAI (nên sớm trước)
- Mã: lớn hơn trước — SAI (nên nhỏ trước)

Chỉ đổi dấu điểm (`-points`) trong tuple mà KHÔNG dùng `reverse=True` mới đúng mọi tiêu chí.

---

## 5. Big-O

### `priority_list(waitlist)`
- Duyệt waitlist để tạo khóa tuple: O(n)
- `sorted` với khóa tuple: O(n log n)
- Tổng: **O(n log n)**
- Tra `TIER_RANK` là O(1) vì là dict (bảng băm), tra mỗi phần tử một lần khi tạo khóa.

### `upgrade(waitlist, seats_text)`
- Kiểm tra waitlist trống: O(1)
- `priority_list(waitlist)`: O(n log n)
- Lấy k phần tử đầu: O(k)
- Tạo set codes: O(k)
- Lọc remaining: O(n)
- Gán lại waitlist[:] = remaining: O(n)
- Tổng: **O(n log n)** (chiếm độ phức tạp của priority_list)

Với n=30.000: O(n log n) ≈ 30.000 × 15 ≈ 450.000 phép toán, chạy trong 2 giây. ✓
