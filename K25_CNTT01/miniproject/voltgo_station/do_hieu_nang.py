# do_hieu_nang.py - FR-09 (Nhóm B, AI-1)
# Đo hiệu năng lấy hết phần tử của list.pop(0), LinkedQueue.dequeue(), deque.popleft().

import timeit
from collections import deque
from ctdl import LinkedQueue


def _xoa_het_list(ds):
    while ds:
        ds.pop(0)


def _xoa_het_linked_queue(hang):
    while not hang.is_empty():
        hang.dequeue()


def _xoa_het_deque(hang_doi):
    while hang_doi:
        hang_doi.popleft()


def do_goi_het(cac_n):
    """
    Với mỗi n: dựng sẵn list, LinkedQueue, deque n phần tử, đo timeit (number=1)
    thời gian lấy hết. Trả list (n, ms_list, ms_linked, ms_deque), làm tròn 1 chữ số.
    """
    ket_qua = []
    for n in cac_n:
        ds_list = list(range(n))
        t_list = timeit.timeit(lambda: _xoa_het_list(ds_list), number=1)
        ms_list = round(t_list * 1000, 1)

        hang = LinkedQueue()
        for i in range(n):
            hang.enqueue(i)
        t_linked = timeit.timeit(lambda: _xoa_het_linked_queue(hang), number=1)
        ms_linked = round(t_linked * 1000, 1)

        hang_doi = deque(range(n))
        t_deque = timeit.timeit(lambda: _xoa_het_deque(hang_doi), number=1)
        ms_deque = round(t_deque * 1000, 1)

        ket_qua.append((n, ms_list, ms_linked, ms_deque))
    return ket_qua
