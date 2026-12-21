"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _normalize_phone(phone_text):
    """Loại bỏ khoảng trắng trong chuỗi số điện thoại."""
    return phone_text.replace(" ", "")


def _validate_phone(phone_text):
    """Kiểm tra số điện thoại 10 chữ số, bắt đầu bằng 0; trả về số đã chuẩn hóa."""
    phone = _normalize_phone(phone_text)
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1".

    Raises ValueError("Dòng thuốc sai dạng: <phần sai>") nếu định dạng không đúng,
    hoặc ValueError("Thuốc lặp trong đơn: <MÃ>") nếu mã thuốc trùng (không phân biệt hoa thường).
    """
    if text is None or not text.strip():
        raise ValueError("Dòng thuốc sai dạng: " + str(text))
    parts = [p.strip() for p in text.split(",")]
    result = []
    seen = set()
    for part in parts:
        if not part:
            raise ValueError("Dòng thuốc sai dạng: " + part)
        # Muster: MÃ xSỐ LƯỢNG, mã 2-8 chữ/số, số lượng 1-10 (x/X không phân biệt hoa thường)
        # Yêu cầu ít nhất một khoảng trắng trước x/X để tránh trường hợp "AMOX 2" bị hiểu sai là AMO x 2
        m = re.match(r'^([A-Za-z0-9]{2,8})[ ]+[xX][ ]*(\d+)$', part)
        if not m:
            raise ValueError("Dòng thuốc sai dạng: " + part)
        code = m.group(1).upper()
        qty = int(m.group(2))
        if qty < 1 or qty > 10:
            raise ValueError("Dòng thuốc sai dạng: " + part)
        if code in seen:
            raise ValueError("Thuốc lặp trong đơn: " + code)
        seen.add(code)
        result.append((code, qty))
    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx.

    Kiểm tra đầy đủ dữ liệu trước khi cấp mã đơn (đơn lỗi không lấy mã, mã đơn liên tục).
    Gom đơn theo khách trong by_phone (dict của list) để tra cứu O(1).
    """
    phone = _validate_phone(phone_text)       # có thể ném ValueError
    items = parse_items(items_text)           # có thể ném ValueError (dạng hoặc lặp)
    # Chỉ tạo mã đơn sau khi dữ liệu đã hợp lệ toàn bộ
    order_id = "DT%04d" % book["next"]
    book["next"] += 1
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo.

    Tra cứu O(1) qua dict by_phone, KHÔNG duyệt toàn bộ đơn.
    """
    phone = _normalize_phone(phone_text)
    if phone not in book["by_phone"] or not book["by_phone"][phone]:
        raise ValueError("Khách %s chưa có đơn" % phone)
    return list(book["by_phone"][phone])


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    phone = _normalize_phone(phone_text)
    if phone not in book["by_phone"] or not book["by_phone"][phone]:
        raise ValueError("Khách %s chưa có đơn" % phone)
    totals = {}
    order = []  # thứ tự lần xuất hiện đầu tiên của mỗi mã thuốc
    for oid in book["by_phone"][phone]:
        for code, qty in book["orders"][oid]["items"]:
            if code not in totals:
                totals[code] = 0
                order.append(code)
            totals[code] += qty
    best_code = None
    best_qty = -1
    for code in order:            # duyệt theo thứ tự xuất hiện → bằng nhau giữ thuốc trước
        if totals[code] > best_qty:
            best_qty = totals[code]
            best_code = code
    return (best_code, best_qty)


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn.

    Xóa đơn khỏi orders và khỏi danh sách của khách trong by_phone.
    """
    oid = order_text.strip().upper()
    if oid not in book["orders"]:
        raise ValueError("Không có đơn %s" % oid)
    phone = book["orders"][oid]["phone"]
    del book["orders"][oid]
    book["by_phone"][phone] = [x for x in book["by_phone"][phone] if x != oid]
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]
    return phone
