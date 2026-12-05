import re

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    code = code.strip().upper()
    if not re.fullmatch(r"PC[0-9]{4}", code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    if not re.fullmatch(r"[0-9]+", amount_text.strip()):
        raise ValueError("Số tiền phải là số nguyên dương")
    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương") from None
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    order = [code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    code = code.strip().upper()
    count = 0
    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1
    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")
    return count


def compact(orders):
    write = 0
    assigns = 0
    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if read != write:
                orders[write], orders[read] = orders[read], orders[write]
                assigns += 2
            write += 1
    return write, assigns


def drop_cancelled(orders):
    kept, _ = compact(orders)
    removed = len(orders) - kept
    del orders[kept:]
    return removed


def merge_duplicates(orders):
    write = 0
    for read in range(len(orders)):
        if write == 0 or orders[read][0] != orders[write - 1][0]:
            if read != write:
                orders[write] = orders[read]
            write += 1
    removed = len(orders) - write
    del orders[write:]
    return removed


def reverse_in_place(orders):
    left, right = 0, len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
