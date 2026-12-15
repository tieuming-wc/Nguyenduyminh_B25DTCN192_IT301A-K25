"""
tram_sac.py - Ứng dụng trạm sạc: xếp hàng, gọi xe, rời hàng (FR-05 – FR-07)
"""

import re
from collections import deque
from ctdl import LinkedQueue


def chuan_hoa_bien_so(bien_so_text):
    """Chuẩn hoá biển số theo dạng 2 chữ số, 1 chữ cái, -, 3 chữ số, ., 2 chữ số.

    Ví dụ: 51K-123.45. Ném ValueError("Biển số không hợp lệ") nếu sai định dạng.
    """
    bien_so_text = bien_so_text.strip().upper()
    if not re.fullmatch(r"\d{2}[A-Z]-\d{3}\.\d{2}", bien_so_text):
        raise ValueError("Biển số không hợp lệ")
    return bien_so_text


def _kiem_tra_pin(pin_text):
    """Kiểm tra pin là số nguyên từ 0 đến 100, ném ValueError nếu không."""
    try:
        pin = int(pin_text)
    except (ValueError, TypeError):
        raise ValueError("Pin phải là số nguyên từ 0 đến 100")
    if pin < 0 or pin > 100:
        raise ValueError("Pin phải là số nguyên từ 0 đến 100")
    return pin


class TramSac:
    """Quản lý hai hàng chờ (ưu tiên và thường) và xe gần gọi."""

    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._dem_uu_tien_lien_tiep = 0

    def xe_den(self, bien_so_text, pin_text):
        """Xe đến trạm, xếp vào hàng tương ứng.

        Trả ("uu_tien", bien_so) hoặc ("thuong", bien_so).
        """
        bien_so = chuan_hoa_bien_so(bien_so_text)
        pin = _kiem_tra_pin(pin_text)
        if bien_so in self.hang_uu_tien.to_list() or bien_so in self.hang_thuong.to_list():
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        """Gọi xe vào trụ sạc theo quy tắc ưu tiên / 3-lần.

        Trả biển số xe được gọi, hoặc None nếu hai hàng rỗng.
        """
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None
        if (self._dem_uu_tien_lien_tiep >= 3
                and not self.hang_thuong.is_empty()):
            bien_so = self.hang_thuong.dequeue()
            self._dem_uu_tien_lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self._dem_uu_tien_lien_tiep += 1
        else:
            bien_so = self.hang_thuong.dequeue()
            self._dem_uu_tien_lien_tiep = 0
        self.gan_day.append(bien_so)
        return bien_so

    def roi_hang(self, bien_so_text):
        """Xe rời hàng chờ.

        Trả True nếu đã xoá, False nếu không tìm thấy trong hai hàng.
        """
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        """Trả (số xe ưu tiên, số xe thường)."""
        return (self.hang_uu_tien.size(), self.hang_thuong.size())
