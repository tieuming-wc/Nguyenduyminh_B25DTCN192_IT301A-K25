# Phân tích và thiết kế: sản phẩm đã xem gần đây

## 1. Input / Output

| Phương thức | Đầu vào (kiểu) | Trả về / tác dụng (trường hợp thường) | Trong các bẫy |
|---|---|---|---|
| `RecentlyViewed(limit)` | `limit: int` | Khởi tạo deque rỗng, `maxlen = limit` | `limit` không phải int dương → `ValueError("Giới hạn phải là số nguyên dương")` |
| `view(product)` | `product: str` | Ghi nhận sản phẩm, cập nhật thứ tự | Chuẩn hóa `" sp01 "` → `"SP01"`; `" "` / `""` bị bỏ qua; đã có → đưa lên đầu không trùng |
| `items()` | — | `list[str]`, mới nhất trước | Trả `[]` khi chồng rỗng |
| `set_limit(limit)` | `limit: int` | Đổi `maxlen`, giữ sản phẩm mới nhất | Sai kiểu/âm → `ValueError`; danh sách giữ nguyên khi lỗi |
| `clear()` | — | Xóa toàn bộ lịch sử | Sau clear, xem tiếp bắt đầu lại từ đầu với giới hạn hiện tại |

## 2. Đầu nào là mới nhất; maxlen bỏ phía nào

- **Bên trái (index 0) = mới nhất**, bên phải = cũ nhất.
- `deque(maxlen=N)`: khi dùng `appendleft` và deque đã đầy, phần tử bị tự động loại là phần tử ở **bên phải** = sản phẩm cũ nhất. Đúng yêu cầu.
- **Lưu ý (Lesson 04, mục 4.2):** nếu nhầm và dùng `append` (thêm bên phải) thì phần tử mới nhất sẽ nằm bên phải, và `maxlen` sẽ loại phần tử ở bên trái = sản phẩm mới nhất — sai hoàn toàn. Do đó phải dùng `appendleft` để mới nhất ở trái, cũ nhất bị loại ở phải.

## 3. Các bước của view; chạy tay (ví dụ mục 2.3, giới hạn 3)

| Lượt xem | Chuẩn hóa | Hành động | Danh sách sau lượt (mới nhất trước) |
|---|---|---|---|
| `"SP01"` | `"SP01"` | chưa có → appendleft | `['SP01']` |
| `"sp02"` | `"SP02"` | chưa có → appendleft | `['SP02', 'SP01']` |
| `" SP03 "` | `"SP03"` | chưa có → appendleft (đầy, loại SP01 bên phải) | `['SP03', 'SP02', 'SP01']` |
| `"SP04"` | `"SP04"` | chưa có → appendleft (đầy, loại SP01) | `['SP04', 'SP03', 'SP02']` |
| `"SP02"` | `"SP02"` | **đã có** → remove(`SP02`) rồi appendleft | `['SP02', 'SP04', 'SP03']` |
| `"   "` | `""` | rỗng → bỏ qua | `['SP02', 'SP04', 'SP03']` |

Kết quả khớp kịch bản chạy thử.

## 4. set_limit

`maxlen` của `deque` **không thay đổi được** sau khi tạo (thuộc tính chỉ đọc). Do `set_limit` phải:
1. Kiểm tra `limit` (cùng quy tắc với `__init__`), ném `ValueError` nếu sai — danh sách giữ nguyên.
2. Tạo `deque` mới với `maxlen = limit`, sao chép các sản phẩm mới nhất (bên trái) từ deque cũ, cắt theo `[:limit]`.
3. Gán lại `self._items`.

Ví dụ: giảm từ 4 xuống 2 → chỉ giữ 2 phần tử đầu (mới nhất); tăng lên 3 → giữ nguyên 2 phần tử, có thể thêm được đến 3.

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `RecentlyViewed(0)` | `ValueError("Giới hạn phải là số nguyên dương")` | Đúng |
| `RecentlyViewed(3)`, xem `"A","B","C","A"` | `['A', 'C', 'B']` | Đúng |
| `RecentlyViewed(3)`, xem `"sp01"," SP01 ","   ",""` | `['SP01']` | Đúng |
| `RecentlyViewed(1)`, xem `"A","B"` | `['B']` | Đúng |
| `RecentlyViewed(4)`, xem `A,B,C,D`, `set_limit(2)`, `set_limit(3)`, xem `E,F` | `['F', 'E', 'D']` | Đúng |
| `RecentlyViewed(2)`, xem `"A"`, `clear()`, xem `"B"` | `['B']` | Đúng |

## 6. Độ phức tạp

| Phương thức | Big-O (theo N = giới hạn) | Lý do |
|---|---|---|
| `view` | O(N) | `code in self._items` O(N), `remove` O(N), `appendleft` O(1) |
| `items` | O(N) | Sao chép deque thành list |
| `set_limit` | O(N) | Tạo danh sách mới, cắt `[:limit]`, tạo deque mới |

**Vì sao chấp nhận được khi N nhỏ:** Giới hạn N thường rất nhỏ (mặc định 20, tối đa vài chục), nên O(N) mỗi lượt xem là rất nhanh. Test với 200.000 lượt xem và N=20 hoàn thành dưới 2 giây vì mỗi lần chỉ cần ~20 phép so sánh, tổng khoảng 4 triệu phép — nhỏ cho máy hiện đại.

**So sánh với list + `insert(0, ...)`:** List dùng `insert(0, x)` tốn O(N) vì phải dịch toàn bộ phần tử, và `pop()` từ cuối O(1) nhưng kiểm tra trùng vẫn O(N). Tuy nhiên list không có `maxlen` tự động, phải tự quản lý độ dài, và `insert(0)` liên tục dịch mảng là tốn kém hơn deque khi N lớn. Lesson 04 khuyên dùng deque vì `appendleft`/`popleft` đều O(1) và có `maxlen` tự động loại phần tử cũ nhất.
