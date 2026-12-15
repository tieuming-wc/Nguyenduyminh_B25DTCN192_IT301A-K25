"""
do_hieu_nang.py - Đo hiệu năng hàng đợi (FR-09)
"""

import timeit
from collections import deque
from ctdl import LinkedQueue


def _xoa_het_list(lst):
    while lst:
        lst.pop(0)


def _xoa_het_linked(q):
    while not q.is_empty():
        q.dequeue()


def _xoa_het_deque(dq):
    while dq:
        dq.popleft()


def do_goi_het(cac_n):
    """Đo thời gian lấy hết n phần tử bằng list.pop(0), LinkedQueue.dequeue, deque.popleft.

    Trả list các tuple (n, ms_list, ms_linked, ms_deque), làm tròn 1 chữ số.
    """
    ket_qua = []
    for n in cac_n:
        lst = list(range(n))
        q = LinkedQueue()
        for i in range(n):
            q.enqueue(i)
        dq = deque(range(n))

        t_list = timeit.timeit(lambda lst=lst: _xoa_het_list(lst), number=1)
        t_linked = timeit.timeit(lambda q=q: _xoa_het_linked(q), number=1)
        t_deque = timeit.timeit(lambda dq=dq: _xoa_het_deque(dq), number=1)

        ket_qua.append((
            n,
            round(t_list * 1000, 1),
            round(t_linked * 1000, 1),
            round(t_deque * 1000, 1),
        ))
    return ket_qua
