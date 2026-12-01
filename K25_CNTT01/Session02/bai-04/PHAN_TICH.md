# Phân tích lỗi: báo cáo bảng giá

## 1. Dòng lệnh làm đổi thứ tự niêm yết; cách sửa; bộ nhớ phụ

- Dòng lệnh `prices.sort(reverse=True)` trong `top_prices` làm đổi thứ tự niêm yết vì phương thức `list.sort()` sắp xếp **tại chỗ** (in-place), sửa trực tiếp list `prices` ban đầu.
- Cách viết lại bằng cách tạo bản sao đã sắp xếp:
  ```python
  ranked = sorted(prices, reverse=True)
  return ranked[:k]
  ```
- Bộ nhớ phụ của `top_prices` sau khi sửa là **O(n)** (với `n` là số phần tử của `prices`), vì `sorted(prices, reverse=True)` tạo một list mới gồm `n` phần tử (và `ranked[:k]` tạo thêm tối đa `k` phần tử, tổng bộ nhớ phụ vẫn là O(n)).

## 2. Chuyện gì xảy ra với ranked = prices.sort(reverse=True)

- `prices` vẫn bị sắp xếp lại tại chỗ (mất thứ tự niêm yết ban đầu).
- Đồng thời `list.sort()` trả về `None`, nên biến `ranked` nhận giá trị `None`.
- Khi thực hiện `return ranked[:k]`, Python sẽ báo lỗi `TypeError: 'NoneType' object is not subscriptable` vì không thể cắt lát (slice) trên `None`.

## 3. Bản sao trong average_price

- Với gian hàng 100.000 sản phẩm, dòng `copy = prices[:]` tạo thêm một list mới gồm **100.000 phần tử** trong bộ nhớ.
- Hàm **không cần** bản sao này vì hàm chỉ duyệt qua từng phần tử để tính tổng (`total += p`), không hề thay đổi nội dung list `prices`.
- Bộ nhớ phụ trước khi sửa: **O(n)** (do tạo list `copy` kích thước `n`).
- Bộ nhớ phụ sau khi sửa (duyệt trực tiếp trên `prices`): **O(1)** (chỉ dùng thêm một biến đơn `total`).

## 4. ZeroDivisionError và cách sửa

- `average_price([])` báo `ZeroDivisionError: division by zero` vì khi danh sách rỗng, `len(prices)` bằng `0`, phép chia `total / len(prices)` thực hiện chia cho `0`.
- Cách sửa: kiểm tra danh sách rỗng trước khi tính toán và trả về `None`:
  ```python
  if not prices:
      return None
  ```

## 5. discounted = prices có tạo list mới không; lệnh làm giảm giá niêm yết

- Sau lệnh `discounted = prices`, `discounted` và `prices` **không phải** hai list khác nhau; cả hai là hai tên cùng tham chiếu đến **cùng một đối tượng list** trong bộ nhớ.
- Lệnh `discounted[i] = discounted[i] * (100 - percent) // 100` ghi đè giá đã giảm trực tiếp vào các phần tử của list chung đó, khiến giá niêm yết trong `prices` bị giảm theo.

## 6. Cách viết cheapest_after_discount với bộ nhớ phụ O(1)

- Cách viết lại không sửa `prices` và chỉ dùng bộ nhớ phụ O(1):
  ```python
  if not prices:
      return None
  min_price = prices[0] * (100 - percent) // 100
  for p in prices:
      discounted = p * (100 - percent) // 100
      if discounted < min_price:
          min_price = discounted
  return min_price
  ```
- Không cần tạo list giá sau giảm vì ta chỉ cần giữ lại **một giá trị nhỏ nhất** (`min_price`) trong quá trình duyệt tuần tự từng phần tử, tính giá sau giảm tạm thời cho từng sản phẩm rồi so sánh cập nhật ngay lập tức.

## 7. Bảng độ phức tạp sau khi sửa

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `top_prices` | O(n log n) | O(n) |
| `average_price` | O(n) | O(1) |
| `cheapest_after_discount` | O(n) | O(1) |
