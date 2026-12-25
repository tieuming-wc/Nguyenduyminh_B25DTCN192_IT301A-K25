# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output của từng chức năng

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|-----------|---------------------|--------------------------|-------------------------|
| 1. Xem bưu cục | — | `i. Tên: n bưu phẩm` | — |
| 2. Nhận bưu phẩm | office_text, code, time_text | `Đã nhận <mã> tại bưu cục <tên>` | `Lỗi: Bưu cục phải từ 1 đến <k>`<br>`Lỗi: Mã bưu phẩm phải có dạng VP và 4 chữ số`<br>`Lỗi: Mã bưu phẩm đã có: <mã>`<br>`Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00`<br>`Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)` |
| 3. Xem bảng kê chung | — | `i. <giờ> | <mã>` + `Tổng <n> bưu phẩm, <c> phép so sánh` | — |
| 4. Xem khung giờ | start_text, end_text | `i. <giờ> | <mã>` trong khung (cả hai đầu) | `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc`<br>`Không có bưu phẩm trong khung giờ này` |
| 5. Thoát | — | `Tạm biệt!` | — |

### Các bẫy dữ liệu
- **Bẫy 1 (cùng giờ):** VP1001 (Cầu Giấy) và VP1002 (Hà Đông) cùng 07:10 → VP1001 trước vì Cầu Giấy đứng trước.
- **Bẫy 2 (trống/đơn):** Không bưu cục hoặc rỗng → bảng kê rỗng, 0 phép so sánh. Một bưu cục → trả list mới.
- **Bẫy 3 (không sửa dữ liệu):** Sau merge_all, danh sách từng bưu cục vẫn nguyên vẹn.
- **Bẫy 4 (thứ tự kiểm tra):** Số bưu cục kiểm tra trước, dù mã và giờ cũng sai.
- **Bẫy 5 (lớn):** 20 × 2000 = 40.000, trộn trong 3 giây; không dùng sort()/sorted().

## 2. Luồng chương trình (mã giả)

```
HÀM main():
    offices ← make_offices()
    LẶP vĩnh viễn:
        in menu chính
        choice ← đọc từ bàn phím
        CHOÍC choice:
            "1": VỚI i, (tên, danh_sách) TỪ offices (bắt đầu 1):
                     in i, tên, len(danh_sách), "bưu phẩm"
            "2": office_text ← đọc "Bưu cục số: "
                 code        ← đọc "Mã bưu phẩm: "
                 time_text   ← đọc "Giờ nhận (HH:MM): "
                 THỬ: (code_result, office_name) ← add_parcel(offices, office_text, code, time_text)
                      in "Đã nhận", code_result, "tại bưu cục", office_name
                 BẮT ValueError là e: in "Lỗi:", e
            "3": (merged, count) ← merge_all(offices)
                 VỚI i, (t, c) TỪ merged (bắt đầu 1): in i, t, "|", c
                 in "Tổng", len(merged), "bưu phẩm,", count, "phép so sánh"
            "4": start_text ← đọc "Giờ bắt đầu (HH:MM): "
                 end_text   ← đọc "Giờ kết thúc (HH:MM): "
                 THỬ: results ← in_window(offices, start_text, end_text)
                      NẾU results rỗng: in "Không có bưu phẩm trong khung giờ này"
                      KHÁC: VỚI i, (t, c) TỪ results: in i, t, "|", c
                 BẮT ValueError là e: in "Lỗi:", e
            "5": in "Tạm biệt!" ; NGẮT
            KHÁC: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Giải thuật merge_all từng bước

### Ý tưởng
Trộn lần lượt: bắt đầu với list kết quả rỗng, lần lượt trộn kết quả hiện tại với danh sách của mỗi bưu cục (theo thứ tự trong offices). Mỗi lần trộn dùng merge_two.

### Hàm merge_two(left, right)
```
i ← 0, j ← 0, comparisons ← 0, result ← []
MẶC ĐỆ i < len(left) VÀ j < len(right):
    comparisons ← comparisons + 1
    NẾU left[i].giờ <= right[j].giờ:     // <= lấy left trước khi cùng giờ
        result.thêm(left[i]); i ← i + 1
    KHÁC: result.thêm(right[j]); j ← j + 1
result.đính_sau(left[i:]); result.đính_sau(right[j:])
TRẢ (result, comparisons)
```

### Chạy tay trên dữ liệu mẫu

Dữ liệu:
- Cầu Giấy: [("07:10","VP1001"), ("08:40","VP1004"), ("10:05","VP1007")]
- Hà Đông: [("07:10","VP1002"), ("09:00","VP1005")]
- Long Biên: [("06:55","VP1003"), ("08:40","VP1006"), ("11:30","VP1008")]

Lần 1: merge_two([], Cầu Giấy) → left trống, lấy hết right, 0 phép so sánh
- Kết quả: [VP1001, VP1004, VP1007], tổng = 0

Lần 2: merge_two(kq Lần 1, Hà Đông)
| Bước | So sánh | left[i] | right[j] | ≤? | Lấy | comp |
|------|---------|---------|----------|-----|-----|------|
| 1 | VP1001(07:10) vs VP1002(07:10) | 07:10 | 07:10 | Có | VP1001 | 1 |
| 2 | VP1004(08:40) vs VP1002(07:10) | 08:40 | 07:10 | Không | VP1002 | 2 |
| 3 | VP1004(08:40) vs VP1005(09:00) | 08:40 | 09:00 | Có | VP1004 | 3 |
| 4 | VP1007(10:05) vs VP1005(09:00) | 10:05 | 09:00 | Không | VP1005 | 4 |
| — | right hết → lấy dư left | — | — | — | VP1007 | — |
- Tổng = 0 + 4 = 4

Lần 3: merge_two(kq Lần 2, Long Biên)
| Bước | So sánh | left[i] | right[j] | ≤? | Lấy | comp |
|------|---------|---------|----------|-----|-----|------|
| 1 | VP1001(07:10) vs VP1003(06:55) | 07:10 | 06:55 | Không | VP1003 | 5 |
| 2 | VP1001(07:10) vs VP1006(08:40) | 07:10 | 08:40 | Có | VP1001 | 6 |
| 3 | VP1002(07:10) vs VP1006(08:40) | 07:10 | 08:40 | Có | VP1002 | 7 |
| 4 | VP1004(08:40) vs VP1006(08:40) | 08:40 | 08:40 | Có | VP1004 | 8 |
| 5 | VP1005(09:00) vs VP1006(08:40) | 09:00 | 08:40 | Không | VP1006 | 9 |
| 6 | VP1005(09:00) vs VP1008(11:30) | 09:00 | 11:30 | Có | VP1005 | 10 |
| 7 | VP1007(10:05) vs VP1008(11:30) | 10:05 | 11:30 | Có | VP1007 | 11 |
| — | left hết → lấy dư right | — | — | — | VP1008 | — |
- Tổng = 4 + 7 = 11

Kết quả cuối: [VP1003, VP1001, VP1002, VP1004, VP1005, VP1007, VP1008]
Số phép so sánh sau từng bưu cục: 0, 4, 11

## 4. Vì sao <= trong merge_two và thứ tự trộn bảo đảm quy định cùng giờ

Toán tử <= nghĩa là: khi left[i].giờ == right[j].giờ, điều kiện left[i][0] <= right[j][0] đúng → phần tử của list trái được lấy trước.
Trong merge_all, list trái luôn là kết quả đã trộn từ các bưu cục đứng trước trong offices; list phải là bưu cục đang thêm vào (đứng sau). Do đó, khi hai bưu phẩm từ hai bưu cục khác nhau cùng giờ, bưu phẩm của bưu cục đứng trước trong offices luôn xuất hiện trước → đảm bảo tính ổn định theo thứ tự bưu cục.
Ví dụ Bẫy 1: VP1001 (Cầu Giấy, vị trí 0) và VP1002 (Hà Đông, vị trí 1) cùng 07:10. Khi trộn Cầu Giấy vào trước, rồi trộn Hà Đông vào, VP1001 ở bên trái → được lấy trước khi giờ bằng.

## 5. Chi phí khi có k bưu cục, mỗi bưu cục m bưu phẩm

### Trộn lần lượt (phương pháp hiện tại)
Lần thứ t (t = 1..k): trộn list kết quả ((t-1)·m phần tử) với list bưu cục thứ t (m phần tử). Số phần tử chép ở lần t là t·m.
Tổng: ∑ t·m = m · k(k+1)/2 ≈ k²·m/2
Với k=20, m=2000: khoảng 400.000 phần tử chép — chạy trong ít giây, đáp ứng yêu cầu 3 giây.

### Cách trộn khác tốn ít hơn (chỉ mô tả)
Dùng trộn theo cấp số nhị phân (divide-and-conquer): chia k bưu cục thành hai nửa, trộn đệ quy từng nửa, sau đó trộn hai nửa kết quả. Mỗi bưu phẩm tham gia vào khoảng log₂k lần trộm thay vì k-1 lần. Tổng chi phí O(k·m·log k), ít hơn很多 so với O(k²·m/2) khi k lớn. Yêu cầu bài toán là trộn lần lượt (Session 17), nên triển khai theo cách đó.
