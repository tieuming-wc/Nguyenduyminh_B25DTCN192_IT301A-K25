"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    s = text.strip()
    if len(s) != 5 or s[2] != ":" or not (s[:2].isdigit() and s[3:].isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(s[:2])
    minute = int(s[3:])
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return s


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = code.strip().upper()
    for show in shows:
        if show[0] == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code_norm = code.strip().upper()
    if not code_norm:
        raise ValueError(f"Mã suất trống hoặc đã có: {code_norm}")
    for show in shows:
        if show[0] == code_norm:
            raise ValueError(f"Mã suất trống hoặc đã có: {code_norm}")
    film_norm = film.strip()
    if not film_norm:
        raise ValueError("Tên phim không được để trống")
    time_norm = check_time(time_text)
    seats_s = seats_text.strip()
    if not seats_s.isdigit() or not (0 <= int(seats_s) <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code_norm, film_norm, time_norm, int(seats_s)])
    return code_norm


def _comes_before(a, b, mode):
    """Trả về True nếu suất a đứng trước suất b theo mode ('gio' hoặc 'ghe')."""
    if mode == "gio":
        return (a[2], a[0]) < (b[2], b[0])
    return (-a[3], a[0]) < (-b[3], b[0])


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if not shows:
        return [], 0
    rows = [s[:] for s in shows]
    n = len(rows)
    passes = 0
    for i in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            if _comes_before(rows[j + 1], rows[j], mode):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                swapped = True
        if not swapped:
            break
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty_s = qty_text.strip()
    if not qty_s.isdigit() or not (1 <= int(qty_s) <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_s)
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
