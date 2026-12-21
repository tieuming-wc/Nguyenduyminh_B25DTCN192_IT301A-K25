"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys
import re


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    text = text.strip()
    if not text:
        raise ValueError("Dòng sản phẩm sai dạng: ")
    # Định dạng: SKU xSỐ, SKU 4-10 ký tự alnum, x/X là phân cách, số lượng 1-50
    m = re.match(r'^([A-Za-z0-9]{4,10})[ ]+[xX][ ]*(\d+)$', text)
    if not m:
        raise ValueError("Dòng sản phẩm sai dạng: " + text)
    sku = m.group(1).upper()
    qty = int(m.group(2))
    if qty < 1 or qty > 50:
        raise ValueError("Dòng sản phẩm sai dạng: " + text)
    return (sku, qty)


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, qty = parse_line(text)
    if sku in cart:
        new_qty = cart[sku] + qty
        if new_qty > 50:
            raise ValueError("Mỗi sản phẩm tối đa 50 cái: " + sku)
        cart[sku] = new_qty
    else:
        # qty đã được parse_line kiểm tra là 1-50
        cart[sku] = qty
    return (sku, cart[sku])


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError("Giỏ không có " + sku)
    qty = cart.pop(sku)
    return qty


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    lines = pasted.split(";")
    parsed = []
    for line in lines:
        line = line.strip()
        if not line:
            raise ValueError("Dòng sản phẩm sai dạng: ")
        sku, qty = parse_line(line)  # có thể ném ValueError
        parsed.append((sku, qty))

    # Mô phỏng thêm vào giỏ tạm để kiểm tra giới hạn 50 trước khi thay đổi giỏ thật
    temp_cart = dict(cart)
    for sku, qty in parsed:
        if sku in temp_cart:
            new_qty = temp_cart[sku] + qty
            if new_qty > 50:
                raise ValueError("Mỗi sản phẩm tối đa 50 cái: " + sku)
            temp_cart[sku] = new_qty
        else:
            temp_cart[sku] = qty

    # Tất cả dòng hợp lệ → áp dụng vào giỏ thật
    cart.clear()
    cart.update(temp_cart)
    return len(parsed)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    result = []
    for n in sizes:
        skus = ["SKU%06d" % i for i in range(n)]
        list_size = sys.getsizeof(skus)
        set_size = sys.getsizeof(set(skus))
        dict_size = sys.getsizeof({sku: i for i, sku in enumerate(skus)})
        result.append((n, list_size, set_size, dict_size))
    return result
