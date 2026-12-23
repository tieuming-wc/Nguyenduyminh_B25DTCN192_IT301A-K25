# test_cua_toi.py - FR-04 (Nhóm A, AI-0)
# Kiểm thử thư viện (FR-01, FR-02) và lịch sạc (FR-03).
# C-06: dùng assert; kiểm tra ngoại lệ bằng try/except (KHÔNG dùng pytest.raises).

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_enqueue_dequeue_rong():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    q.enqueue(10)
    assert q.size() == 1
    assert q.peek() == 10
    assert q.dequeue() == 10
    assert q.is_empty() is True
    assert q.size() == 0


def test_queue_dequeue_rong_bao_loi():
    q = LinkedQueue()
    try:
        q.dequeue()
        assert False, "Không ném ngoại lệ khi dequeue hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_rong_sau_them_lai():
    q = LinkedQueue()
    q.enqueue("x")
    assert q.dequeue() == "x"
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0
    q.enqueue("y")
    assert q.to_list() == ["y"]
    assert q.size() == 1
    assert q.peek() == "y"


def test_queue_roi_hang_dau_giua_cuoi_duy_nhat():
    q = LinkedQueue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    # Giữa
    assert q.roi_hang(2) is True
    assert q.to_list() == [1, 3]
    # Đầu
    assert q.roi_hang(1) is True
    assert q.to_list() == [3]
    # Cuối / duy nhất
    assert q.roi_hang(3) is True
    assert q.is_empty() is True
    assert q.size() == 0
    # Không tìm thấy
    assert q.roi_hang(99) is False


def test_stack_push_pop_peek_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0
    s.push(1)
    s.push(2)
    assert s.size() == 2
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.peek() == 1
    assert s.size() == 1
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0


def test_stack_pop_peek_rong_bao_loi():
    s = LinkedStack()
    for ham in ("pop", "peek"):
        try:
            getattr(s, ham)()
            assert False, f"Không ném ngoại lệ khi {ham} ngăn xếp rỗng"
        except IndexError as e:
            assert str(e) == "ngăn xếp rỗng"


def test_lich_dat_trung_va_huy():
    l = LichSac()
    l.dat_lich("51K-123.45")
    assert l.ds_lich == ["51K-123.45"]
    try:
        l.dat_lich("51K-123.45")
        assert False, "Không ném ngoại lệ khi đặt trùng lịch"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert l.huy_lich("51K-123.45") is True
    assert l.ds_lich == []
    assert l.huy_lich("51K-123.45") is False


def test_lich_hoan_tac_lam_lai():
    l = LichSac()
    l.dat_lich("A")
    l.dat_lich("B")
    assert l.hoan_tac() == "B"
    assert l.ds_lich == ["A"]
    assert l.hoan_tac() == "A"
    assert l.ds_lich == []
    assert l.hoan_tac() is None
    assert l.lam_lai() == "A"
    assert l.ds_lich == ["A"]
    assert l.lam_lai() == "B"
    assert l.ds_lich == ["A", "B"]
    assert l.lam_lai() is None


def test_lich_thao_tac_moi_sau_hoan_tac_xoa_lam_lai():
    l = LichSac()
    l.dat_lich("A")
    assert l.hoan_tac() == "A"
    assert l.ds_lich == []
    # Thao tác mới làm mất các thao tác chờ làm lại
    l.dat_lich("C")
    assert l.ds_lich == ["C"]
    assert l.lam_lai() is None
