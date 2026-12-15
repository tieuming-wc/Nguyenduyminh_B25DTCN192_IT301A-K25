"""
lich_sac.py - Lịch sạc, Hoàn tác, Làm lại (FR-03)
"""

from ctdl import LinkedQueue, LinkedStack
from tram_sac import chuan_hoa_bien_so


class LichSac:
    """Quản lý danh sách lịch sạc với Hoàn tác / Làm lại.

    Thuộc tính: ds_lich (LinkedQueue), _lich_su (LinkedStack), _lam_lai (LinkedStack).
    """

    def __init__(self):
        self.ds_lich = LinkedQueue()
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so_text):
        """Đặt lịch sạc cho xe vào cuối danh sách.

        Trả biển số đã chuẩn hoá. Ném ValueError("Xe đã có lịch sạc") nếu trùng.
        Mọi thao tác mới thành công làm trống ngăn xếp làm lại.
        """
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if bien_so in self.ds_lich.to_list():
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.enqueue(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()
        return bien_so

    def _xay_dung_lai(self, items):
        """Xây lại LinkedQueue từ danh sách items (giữ thứ tự)."""
        moi = LinkedQueue()
        for item in items:
            moi.enqueue(item)
        self.ds_lich = moi

    def huy_lich(self, bien_so_text):
        """Huỷ lịch sạc của xe.

        Trả True nếu đã xoá, False nếu không tìm thấy.
        Ghi ("huy", bien_so, vi_tri) vào lịch sử.
        """
        bien_so = chuan_hoa_bien_so(bien_so_text)
        items = self.ds_lich.to_list()
        if bien_so not in items:
            return False
        vi_tri = items.index(bien_so)
        items.pop(vi_tri)
        self._xay_dung_lai(items)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Hoàn tác thao tác gần nhất, đẩy vào ngăn xếp làm lại.

        Trả biển số liên quan, hoặc None nếu không có thao tác.
        """
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        if loai == "dat":
            bien_so = thao_tac[1]
            self.ds_lich.roi_hang(bien_so)
            self._lam_lai.push(thao_tac)
            return bien_so
        if loai == "huy":
            bien_so = thao_tac[1]
            vi_tri = thao_tac[2]
            items = self.ds_lich.to_list()
            items.insert(vi_tri, bien_so)
            self._xay_dung_lai(items)
            self._lam_lai.push(thao_tac)
            return bien_so
        return None

    def lam_lai(self):
        """Làm lại thao tác vừa hoàn tác, ghi lại vào lịch sử.

        Trả biển số liên quan, hoặc None nếu không có thao tác.
        """
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        if loai == "dat":
            bien_so = thao_tac[1]
            if bien_so in self.ds_lich.to_list():
                raise ValueError("Xe đã có lịch sạc")
            self.ds_lich.enqueue(bien_so)
            self._lich_su.push(thao_tac)
            return bien_so
        if loai == "huy":
            bien_so = thao_tac[1]
            vi_tri = thao_tac[2]
            items = self.ds_lich.to_list()
            items.pop(items.index(bien_so))
            self._xay_dung_lai(items)
            self._lich_su.push(thao_tac)
            return bien_so
        return None
