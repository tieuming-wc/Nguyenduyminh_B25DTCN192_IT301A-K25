# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | `1`/`2` (str) | Danh sách nhân viên có STT | Rỗng: `Chưa có nhân viên nào.`; bằng nhau giữ thứ tự bảng |
| 2 (2 thao tác) | `1`/`2`, mã, doanh số (str) | `Đã cập nhật: ...` / `Đã xóa ... Còn k nhân viên.` | Sai mã: `Lỗi: Không có nhân viên <MÃ>`; sai số: `Lỗi: Doanh số phải là số nguyên dương` |
| 3 | Chọn `3` (str) | `Cao nhất: ...`, `Thấp nhất: ...` | Rỗng: `Chưa có nhân viên nào.`; bằng nhau lấy người đứng trước |
| 4 (2 thống kê) | `1`/`2`, ngưỡng KPI (str) | `Đạt KPI ...` / `Doanh số trung bình: ...,... triệu.` | Rỗng: `Chưa có nhân viên nào.`; sai ngưỡng: `Lỗi: Ngưỡng KPI phải là số nguyên dương` |
| Menu chính, menu phụ | Chuỗi lựa chọn | Chuyển vào chức năng tương ứng | Menu phụ: `Lựa chọn không hợp lệ.`; menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `staff = make_staff()`.
2. Lặp vô hạn: in menu `1–5`, đọc lựa chọn.
3. Gọi `view_menu`, `update_menu`, `best_and_worst`, `stats_menu` tương ứng (bọc `try/except ValueError`); chọn `5` thì chào và thoát.

## 3. Xếp hạng: sort() hay sorted()

- `staff.sort(...)`: sắp xếp **tại chỗ**, làm hỏng thứ tự bảng gốc, bộ nhớ phụ O(1).
- `sorted(staff, ...)`: tạo **list mới** đã sắp xếp (O(n) bộ nhớ phụ), giữ nguyên bảng gốc.
- Chọn **`sorted()`** vì bảng gốc dùng để chấm công nên không được đổi thứ tự, và Timsort của Python giữ nguyên thứ tự gốc khi doanh số bằng nhau.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) (dùng `sorted()`) |
