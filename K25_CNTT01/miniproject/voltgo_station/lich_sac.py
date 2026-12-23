# lich_sac.py - FR-03 (Nhóm A, AI-0)
# Lịch sạc đặt trước với Hoàn tác / Làm lại.
# ds_lich là danh sách lưu các biển số theo thứ tự lượt.
# _lich_su và _lam_lai là LinkedStack.

from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so):
        """
        Thêm bien_so vào cuối ds_lich, ghi ("dat", bien_so) vào _lich_su.
        Trùng bien_so báo ValueError("Xe đã có lịch sạc").
        Mọi thao tác mới thành công làm xóa các thao tác chờ làm lại.
        """
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()

    def huy_lich(self, bien_so):
        """
        Bỏ bien_so ra khỏi ds_lich, ghi ("huy", bien_so, vi_tri) vào _lich_su.
        Trả True nếu tìm thấy, False nếu không.
        """
        if bien_so not in self.ds_lich:
            return False
        vi_tri = self.ds_lich.index(bien_so)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """
        Đưa ds_lich về trước thao tác gần nhất, đẩy thao tác sang _lam_lai.
        Trả biển số tham gia thao tác hoặc None nếu không có thao tác.
        """
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            # Đặt thì hủy bỏ: xóa bien_so ra khỏi ds_lich
            self.ds_lich.remove(bien_so)
        elif loai == "huy":
            # Hủy thì khôi phục: chèn bien_so về vị trí cũ
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, bien_so)
        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        """
        Làm lại thao tác vừa hoàn tác, ghi lại vào _lich_su.
        Trả biển số tham gia thao tác hoặc None nếu không có thao tác.
        """
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            self.ds_lich.append(bien_so)
        elif loai == "huy":
            vi_tri = thao_tac[2]
            self.ds_lich.pop(vi_tri)
        self._lich_su.push(thao_tac)
        return bien_so
