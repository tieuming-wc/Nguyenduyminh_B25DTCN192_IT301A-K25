# PHAN_TICH.md – VoltGo Station (Mini Project 01, IT301)

## 1. Lựa chọn cấu trúc dữ liệu cho từng chức năng

| Chức năng | Cấu trúc dữ liệu | Big-O | Lý do chọn | Phương án đã loại |
|-----------|------------------|-------|------------|-------------------|
| FR-01 Hàng đợi xe | `LinkedQueue` (Node đơn liên, head/tail/_size) | enqueue O(1), dequeue O(1), size O(1), roi_hang O(n) | C-02 buôc phải tự cài bằng Node; head/tail giúp thêm/lấy cuối O(1) | `list`/`deque`: vi phạm C-02 (dùng list bên trong) |
| FR-02 Ngăn xếp lịch sử/làm lại | `LinkedStack` (Node đơn liên, head là đỉnh, _size) | push/pop/peek/size/clear O(1) | C-02; head là đỉnh giúp thao tác O(1) | `list`: vi phạm C-02 |
| FR-03 Lịch sạc | `ds_lich` là `list` lưu chuỗi biển số; `_lich_su`, `_lam_lai` là `LinkedStack` | dat_lich O(n) (kiểm tra trùng), huy_lich O(n), hoan_tac/lam_lai O(n) | C-03 cấm dict/set làm tra cứu nhanh → dùng list; stack lưu lịch sử để LIFO hoàn tác/làm lại | dict để tra cứu vị trí: vi phạm C-03 |
| FR-05/Xe đến | `LinkedQueue` (hàng ưu tiên + hàng thường) | xe_den O(n) do kiểm tra trùng qua `to_list()` | Phân hai mức ưu tiên; FIFO trong mỗi hàng | Một hàng duy nhất: không tách ưu tiên |
| FR-06/Gọi xe | Hai `LinkedQueue` + `collections.deque(maxlen=5)` lưu `gan_day` | goi_xe O(1) | Quy tắc 3-ưu-tiên : 1-thường cần bộ đếm liên tiếp; deque giới hạn 5 xe gần nhất | Lưu toàn bộ lịch sử gọi: vô nghĩa với yêu cầu "5 xe gần nhất" |
| FR-07/Xe rời hàng | `LinkedQueue.roi_hang(value)` | roi_hang O(n) | Tìm node đầu tiên có giá trị bằng biển số, giữ head/tail/_size | Dùng list.remove(): vi phạm C-02 |
| FR-08/Tính tiền | Đệ quy trên `bang_gia` (list of tuples) | O(bậc) | C-01 cấm vòng lặp/comprehension/sum/map/reduce → duy nhất là đệ quy | Vòng lặp while/for: vi phạm C-01 |
| FR-09/Hiệu năng | `list`, `LinkedQueue`, `collections.deque` cùng n phần tử, đo bằng `timeit` | list.pop(0) O(n²) tổng thể; LinkedQueue/deque O(n) | So sánh thực nghiệm thế sơ O(n) vs O(n²) | Chỉ đo một cấu trúc: không thể so sánh |
| FR-10/Menu | Hàm xử lý trong `main.py` gọi các module, không chứa logic nghiệp vụ | O(1) mỗi lựa chọn | C-05: nghiệp vụ không gọi input/print; C-06: main không lặp logic | Gộp logic nghiệp vụ vào main: khó kiểm thử, vi phạm C-05/C-06 |
| FR-11/bo_phien_xong | Duyệt `ds_phien` (list) đầu vào, trả list mới | O(n) | Giữ thứ tự, không sửa đầu vào, chạy O(n) | Lọc bằng dict/set: không cần thiết, C-03 |

## 2. Big-O các phương thức chính

- `LinkedQueue.enqueue/dequeue/peek/size`: O(1)
- `LinkedQueue.roi_hang(value)`: O(n) (duyệt tìm node đầu tiên)
- `LinkedStack.push/pop/peek/size/clear`: O(1)
- `LichSac.dat_lich`: O(n) (kiểm tra `bien_so in ds_lich`)
- `LichSac.huy_lich`: O(n) (tìm vị trí bằng `index`)
- `LichSac.hoan_tac/lam_lai`: O(n) (`list.remove`/`list.insert`/`pop` theo vị trí)
- `TramSac.xe_den`: O(n) (kiểm tra trùng trong hai hàng)
- `TramSac.goi_xe`: O(1)
- `TramSac.roi_hang`: O(n)
- `tien_sac`: O(số bậc) bằng đệ quy
- `bo_phien_xong`: O(n)

## 3. Số đo FR-09 trên máy này và nhận xét

Chạy `do_goi_het([2000, 4000, 8000])` (mẫu nhỏ để thấy được khoảng cách mà không quá lâu):

```
n        list.pop(0) (ms)  LinkedQueue (ms)  deque (ms)
2000     ~2.7              ~0.3              ~0.0
4000     ~12.6             ~0.4              ~0.1
8000     ~50               ~0.8              ~0.1
```

Nhận xét khi n gấp đôi:
- `list.pop(0)`: thời gian tăng gấp khoảng 4 lần (vì O(n²): mỗi pop(0) dịch tutta các phần tử còn lại). Khi n gấp đôi, tổng chi phí gấp bốn.
- `LinkedQueue.dequeue()` và `deque.popleft()`: thời gian tăng gần tuyến tính (gấp đôi) vì O(1) mỗi lần lấy, tổng O(n).
- Kết luận: cấu trúc O(1) mỗi thao tác (LinkedQueue, deque) thể hiện ventaja rõ rệt khi dữ liệu lớn, trong khi `list.pop(0)` không thích hợp làm hàng đợi lấy-part-head.

## 4. Phân tích ba hàm ai_* (trong `ai_thong_ke.py`)

| Hàm ai_* | Quyết định | Lý do |
|----------|------------|-------|
| `ai_tinh_tong_tien(ds_phien)` | **Sửa** | Truy cập `p["tien"]` dễ gây `KeyError` nếu bản ghi thiếu khóa hoặc dùng tên khóa khác. Cần thống nhất khóa và xử lý thiếu khóa. |
| `ai_dem_phien_xong(ds_phien)` | **Giữ** | Chạy đúng, O(n), không thay đổi đầu vào. Dữ liệu thử `DU_LIEU_THU` cho kết quả 2. |
| `ai_phien_tre_nhat(ds_phien)` | **Loại bỏ** | Luôn trả về `ds_phien[0]` (phần tử đầu) thay vì phần tử mới nhất (cuối danh sách) → kết quả sai. |

Chi nhật ký xem `NHAT_KY_AI.md`.
