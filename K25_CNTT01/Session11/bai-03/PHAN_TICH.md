# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem mẫu in | templates (list str) | In danh sách mẫu theo thứ tự, mỗi dòng: `<stt>. <mẫu>` | Danh sách rỗng: không in dòng nào |
| 2. Thêm mẫu in | text (str) từ `input("Mẫu in: ")` | `Đã thêm mẫu <n>.` | `Lỗi: Vị trí <p>: ...` (lỗi mẫu); `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` (trống/dài quá) |
| 3. Kiểm tra mẫu (sub-menu 1) | text (str) | `Hợp lệ` / `Không hợp lệ` | `Không hợp lệ` khi mẫu sai |
| 3. Kiểm tra mẫu (sub-menu 2) | text (str) | `Hợp lệ` | Chi tiết lỗi: `Vị trí <p>: dấu '<c>' không có dấu mở`; `Vị trí <p>: dấu '<c>' không khớp với '<o>' ở vị trí <q>`; `Vị trí <q>: dấu nháy kép chưa được đóng`; `Vị trí <q>: dấu '<o>' chưa được đóng` |
| 3. Sub-menu sai | lựa chọn (str) | — | `Lựa chọn không hợp lệ.` |
| 4. Thoát | — | `Đã lưu các mẫu in. Tạm biệt!` | — |
| Menu chính sai | lựa chọn (str) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

```
BẮT ĐẦU
templates = make_templates()  # 3 mẫu có sẵn
LẶP:
    In menu chính (show_menu)
    choice = nhập "Chọn chức năng (1-4): "
    
    Nếu choice == "1":
        Với mỗi mẫu trong templates (index từ 1): in "<index>. <mẫu>"
    
    Nếu choice == "2":
        text = nhập "Mẫu in: "
        THỬ:
            add_template(templates, text)  # gọi clean + check_template
            in "Đã thêm mẫu <len(templates)>."
        BẮT ValueError as e:
            in "Lỗi: " + str(e)
    
    Nếu choice == "3":
        In "1. Chỉ báo đúng/sai  2. Chi tiết lỗi"
        sub = nhập "Chọn cách kiểm tra: "
        Nếu sub == "1":
            text = nhập "Mẫu in: "
            Nếu check_template(text) is None: in "Hợp lệ"
            Ngược lại: in "Không hợp lệ"
        Nếu sub == "2":
            text = nhập "Mẫu in: "
            error = check_template(text)
            Nếu error is None: in "Hợp lệ"
            Ngược lại: in error
        Ngược lại: in "Lựa chọn không hợp lệ."
    
    Nếu choice == "4":
        in "Đã lưu các mẫu in. Tạm biệt!"
        KẾT THÚC
    
    Ngược lại:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

## 3. Chạy tay check_template

### Mẫu: `Giảm (10%]`

| Ký tự (vị trí) | Thao tác | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| G (1) | bỏ qua (không phải ngoặc/nháy) | rỗng | — |
| i (2) | bỏ qua | rỗng | — |
| ệ (3) | bỏ qua | rỗng | — |
| m (4) | bỏ qua | rỗng | — |
| space (5) | bỏ qua | rỗng | — |
| ( (6) | push `(`,6 | `(`@6 | — |
| 1 (7) | bỏ qua | `(`@6 | — |
| 0 (8) | bỏ qua | `(`@6 | — |
| % (9) | bỏ qua | `(`@6 | — |
| ] (10) | PAIRS[']'] = '[', đỉnh là `(`@6 → KHÔNG KHỚP | — | **Lỗi: Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6** |

### Mẫu: `([)]`

| Ký tự (vị trí) | Thao tác | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| ( (1) | push `(`,1 | `(`@1 | — |
| [ (2) | push `[`,2 | `(`@1, `[`@2 | — |
| ) (3) | PAIRS[')'] = '(', đỉnh là `[`@2 → KHÔNG KHỚP | — | **Lỗi: Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2** |
| ] (4) | chưa xử lý vì đã trả lỗi ở trên | — | — |

## 4. Big-O, bộ nhớ

- **Vì sao chỉ đếm số ngoặc là không đủ:** Chỉ đếm số lượng mở/đồng không phát hiện sai thứ tự (ví dụ `([)]` có bằng số lượng nhưng sai thứ tự). Ngăn xếp bắt buộc để kiểm tra tính đúng đắn của cặp đóng gần nhất (LIFO).
- **Big-O theo độ dài mẫu n:** `check_template` chạy O(n) — duyệt từng ký tự một lần, mỗi thao tác ngăn xếp O(1). `add_template` gọi `clean` (O(n)) rồi `check_template` (O(n)) → O(n).
- **Bộ nhớ ngăn xếp nhiều nhất khi nào:** Nếu mẫu chỉ chứa ngoặc mở liên tiếp (ví dụ `{{{[[[(((`), ngăn xếp sẽ chứa tất cả n phần tử → O(n). Trường hợp xấu nhất là toàn bộ ký tự là ngoặc mở chưa đóng.
