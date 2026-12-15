"""
test_cua_toi.py - Kiểm thử thư viện và lịch sạc (FR-01 – FR-03)
Ít nhất 6 hàm test, tập trung vào trường hợp biên.
"""

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_enqueue_dequeue_rong():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert q.size() == 3
    assert q.peek() == 1
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.dequeue() == 3
    assert q.is_empty() is True
    try:
        q.dequeue()
        assert False, "dequeue hàng rỗng phải ném IndexError"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"


def test_queue_roi_hang_dau_cuoi_duy_nhat():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.head.value == "B"
    assert q.tail.value == "C"
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B"]
    assert q.head is q.tail  # còn duy nhất
    assert q.roi_hang("B") is True
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0
    assert q.roi_hang("khong-co") is False


def test_queue_roi_hang_giu_kich_thuoc():
    q = LinkedQueue()
    for i in range(5):
        q.enqueue(i)
    assert q.roi_hang(2) is True
    assert q.size() == 4
    assert q.to_list() == [0, 1, 3, 4]
    assert q.head.value == 0
    assert q.tail.value == 4
    assert q.roi_hang(99) is False
    assert q.size() == 4


def test_queue_loc_sau_khi_lay_het():
    q = LinkedQueue()
    q.enqueue(10)
    assert q.dequeue() == 10
    assert q.is_empty() is True
    assert q.head is None and q.tail is None
    q.enqueue(20)
    q.enqueue(30)
    assert q.dequeue() == 20
    assert q.peek() == 30
    assert q.size() == 1
    q.enqueue(40)
    assert q.to_list() == [30, 40]


def test_stack_push_pop_rong():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0
    s.push("x")
    s.push("y")
    assert s.size() == 2
    assert s.peek() == "y"
    assert s.pop() == "y"
    assert s.pop() == "x"
    assert s.is_empty() is True
    try:
        s.pop()
        assert False, "pop ngăn xếp rỗng phải ném IndexError"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"
    try:
        s.peek()
        assert False, "peek ngăn xếp rỗng phải ném IndexError"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"


def test_stack_clear():
    s = LinkedStack()
    s.push(1)
    s.push(2)
    s.push(3)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    s.push(9)
    assert s.peek() == 9
    assert s.size() == 1


def test_lich_sac_dat_huy_hoan_tac_lam_lai():
    ls = LichSac()
    ls.dat_lich("51K-123.45")
    assert ls.ds_lich.to_list() == ["51K-123.45"]
    try:
        ls.dat_lich("51K-123.45")
        assert False, "đặt lịch trùng phải ném ValueError"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert ls.huy_lich("51K-123.45") is True
    assert ls.ds_lich.is_empty() is True
    assert ls.huy_lich("51K-123.45") is False
    # Hoàn tác thao tác huỷ -> chèn lại
    assert ls.hoan_tac() == "51K-123.45"
    assert ls.ds_lich.to_list() == ["51K-123.45"]
    # Làm lại thao tác huỷ -> xoá lại
    assert ls.lam_lai() == "51K-123.45"
    assert ls.ds_lich.is_empty() is True


def test_lich_sac_hoan_tac_sau_lam_lai_moi():
    """Thao tác mới sau hoàn tác làm mất các thao tác chờ làm lại."""
    ls = LichSac()
    ls.dat_lich("29A-111.11")
    assert ls.hoan_tac() == "29A-111.11"
    assert ls.ds_lich.is_empty() is True
    assert ls.lam_lai() == "29A-111.11"
    assert ls.ds_lich.to_list() == ["29A-111.11"]
    ls.dat_lich("63B-222.22")  # thao tác mới -> làm mất làm lại
    assert ls.lam_lai() is None


def test_lich_sac_huy_o_giu_va_hoan_tac():
    ls = LichSac()
    ls.dat_lich("11A-111.11")
    ls.dat_lich("22B-222.22")
    ls.dat_lich("33C-333.33")
    assert ls.huy_lich("22B-222.22") is True
    assert ls.ds_lich.to_list() == ["11A-111.11", "33C-333.33"]
    bien_so = ls.hoan_tac()
    assert bien_so == "22B-222.22"
    assert ls.ds_lich.to_list() == ["11A-111.11", "22B-222.22", "33C-333.33"]
