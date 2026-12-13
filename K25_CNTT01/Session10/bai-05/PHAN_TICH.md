# Phân tích lỗi: chồng phiếu xuất kho cài bằng chuỗi nút

## 1. Chuỗi nút sau ba lần push; head sau lần pop đầu

Sau ba lần `push("PX01")`, `push("PX02")`, `push("PX03")` (push thêm vào đầu, head là nút mới nhất):

```
head -> [PX03] -> [PX02] -> [PX01] -> None
```

Lần `pop()` đầu tiên của mã hiện tại:
- Đọc `value = self.head.value` → `"PX03"`.
- **Không** gán `self.head = self.head.next`, nên `head` vẫn trỏ tiếp đến nút `[PX03]`.
- **Không** giảm `self._size`, nên `_size` vẫn là 3.

Vì vậy lần `pop` tiếp theo vẫn đọc cùng nút head `[PX03]` → lại trả `"PX03"`. Phiếu PX01, PX02 bị cất deep trong chuỗi nhưng không bao giờ đến lượt vì head không bao giờ dịch chuyển.

## 2. Sửa pop; thứ tự các dòng

Cần bổ sung vào `pop()` (theo đúng thứ tự sau):

```python
value = self.head.value        # 1. Đọc giá trị của nút trên cùng trước
self.head = self.head.next     # 2. Dịch chuyển head xuống nút thứ hai
self._size -= 1                # 3. Giảm kích thước ngăn xếp
return value                   # 4. Trả về mã phiếu đã lấy
```

**Nếu đổi thứ tự "đọc giá trị" và "chuyển head":** nếu gán `self.head = self.head.next` trước rồi mới đọc `self.head.value`, ta sẽ đọc giá trị của nút thứ hai (PX02) thay vì nút đầu tiên (PX03) — sai LIFO, và nếu chồng chỉ còn 1 nút thì `self.head.next` là `None`, đọc `.value` trên `None` sẽ ném `AttributeError`.

## 3. Nút PX03 cũ sau khi sửa

Sau khi `pop()` lấy PX03 và gán `self.head = self.head.next`, không có biến nào (trong `SlipStack`) còn tham chiếu đến nút `[PX03]` cũ. Python sử dụng garbage collector tham chiếu đếm: khi số tham chiếu đến đối tượng giảm về 0, bộ nhớ của nút đó sẽ được giải phóng tự động. Nút PX03 cũ biến thành rác và được thu hồi.

## 4. peek trả None

Đặc tả yêu cầu `peek()` trên chồng rỗng phải ném `IndexError("ngăn xếp rỗng")`, không được trả `None`.

**Tình huống `None` gây lỗi:** màn hình quầy làm tròn và in mã phiếu lên màn hình. Nếu `peek()` trả `None`, code hiển thị có thể viết `print("Trên cùng:", slips.peek())` → in ra `"Trên cùng: None"`. Nhân viên hiểu nhầm là có một phiếu mang mã "None", hoặc code tiếp tục xử lý `None` như một mã phiếu hợp lệ (ví dụ gửi lên hệ thống xuất kho) gây lỗi logic nghiêm trọng. Việc ném lỗi bắt buộc màn hình phải bắt ngoại lệ và hiển thị thông báo rõ ràng thay vì hiển thị `None`.

## 5. Big-O; vì sao cần _size

| Phương thức | Big-O | Lý do |
|---|---|---|
| `push(slip)` | O(1) | Tạo nút mới và gán làm head, không duyệt danh sách. |
| `pop()` | O(1) | Đọc head, chuyển head, giảm `_size`, không duyệt. |
| `peek()` | O(1) | Truy cập trực tiếp `head.value`. |
| `size()` | O(1) | Trả về biến `_size` đã duy trì. |

**Vì sao cần `_size` thay vì đếm nút:** Nếu đếm nút bằng cách duyệt từ `head` đến `None`, mỗi lần gọi `size()` tốn O(n). Màn hình quầy hiển thị số phiếu còn lại liên tục, việc duyệt toàn bộ chuỗi nút mỗi lần làm chậm giao diện, đặc biệt khi chồng dài. Việc duy trì `_size` trong `push`/`pop` giúp `size()` luôn O(1).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Chồng 1 phiếu: `push("PX01")`, rồi `pop()` | Trả `"PX01"`, sau đó `is_empty() == True`, `size() == 0` | Đúng |
| Pop trên chồng rỗng: `SlipStack()` mới, gọi `pop()` | Ném `IndexError("ngăn xếp rỗng")` | Đúng |
| Push sau khi pop hết: `push("A")`, `push("B")`, `pop()`, `pop()`, rồi `push("X")`, `pop()` | Trả `"X"`, sau đó chồng rỗng | Đúng |
| Peek hai lần liên tiếp: `push("A")`, `push("B")`, `peek()`, `peek()` | Cả hai lần đều trả `"B"`, chồng vẫn có 2 phiếu | Đúng |

