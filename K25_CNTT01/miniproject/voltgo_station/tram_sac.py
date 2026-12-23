# tram_sac.py - FR-05, FR-06, FR-07 (Nhóm B, AI-1)
import re
from collections import deque
from ctdl import LinkedQueue

BIEN_SO_PATTERN = re.compile(r"^\d{2}[A-Za-z]-\d{3}\.\d{2}$")


def chuan_hoa_bien_so(bien_so_text):
    """
    Chuẩn hoá biển số theo định dạng: 2 chữ số, 1 chữ cái, "-", 3 chữ số, ".", 2 chữ số.
    Ví dụ: "51k-123.45" -> "51K-123.45".
    Sai báo ValueError("Biển số không hợp lệ").
    """
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    mat = BIEN_SO_PATTERN.match(bien_so_text.strip())
    if not mat:
        raise ValueError("Biển số không hợp lệ")
    chuoi = bien_so_text.strip()
    return chuoi[:2] + chuoi[2].upper() + chuoi[3:]


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)  # 5 xe gọi gần nhất, cũ nằm trước
        self._uu_tien_lien_tiep = 0

    def xe_den(self, bien_so_text, pin_text):
        """
        Xe đến trạm: chuẩn hoá biển số, kiểm tra pin, xếp hàng.
        Trả ("uu_tien", bien_so) hoặc ("thuong", bien_so).
        """
        bien_so = chuan_hoa_bien_so(bien_so_text)  # ValueError nếu biển số sai

        try:
            pin = int(pin_text)
        except (ValueError, TypeError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if bien_so in self.hang_uu_tien.to_list() or bien_so in self.hang_thuong.to_list():
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        else:
            self.hang_thuong.enqueue(bien_so)
            return ("thuong", bien_so)

    def goi_xe(self):
        """
        Gọi xe vào trụ: ưu tiên trước, trừ khi đã gọi 3 xe ưu tiên liên tiếp
        và hàng thường có xe thì gọi 1 xe thường (đếm lại từ 0).
        Xe được gọi lưu vào gan_day. Hai hàng rỗng trả None.
        """
        if not self.hang_uu_tien.is_empty():
            if self._uu_tien_lien_tiep >= 3 and not self.hang_thuong.is_empty():
                bien_so = self.hang_thuong.dequeue()
                self._uu_tien_lien_tiep = 0
            else:
                bien_so = self.hang_uu_tien.dequeue()
                self._uu_tien_lien_tiep += 1
        elif not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0
        else:
            return None

        self.gan_day.append(bien_so)
        return bien_so

    def so_xe_cho(self):
        """Trả (số xe ưu tiên, số xe thường)."""
        return (self.hang_uu_tien.size(), self.hang_thuong.size())

    def roi_hang(self, bien_so_text):
        """
        Chuẩn hoá biển số, bỏ xe ở hàng ưu tiên, không có thì ở hàng thường.
        Trả True/False.
        """
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)
