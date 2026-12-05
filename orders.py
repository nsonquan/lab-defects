"""orders.py - Xử lý đơn hàng cho một cửa hàng nhỏ (mã xuất phát cho bài thực hành)."""
import json


RATES = {"SAVE10": 0.1, "SAVE20": 0.2}
TAX_RATE = 0.1
SHIPPING_FEE = 30
FREE_SHIPPING_MIN = 500
FIXED_COUPON_AMOUNT = 50


class Order:
    def __init__(self, id, customer, items=None, coupon=None):
        self.id = id
        self.customer = customer
        self.items = list(items) if items is not None else []
        self.coupon = coupon
        self.status = "new"



def add_item(order, name, price, qty=1):
    order.items.append({"name": name, "price": price, "qty": qty})


def calc_total(order):
    subtotal = 0
    for item in order.items:
        subtotal = subtotal + item["price"] * item["qty"]
    # giảm giá
    if order.coupon:
        if order.coupon == "FIXED50":
         subtotal = max(0, subtotal - FIXED_COUPON_AMOUNT)
        elif order.coupon in RATES: 
          subtotal = subtotal - subtotal * RATES[order.coupon]
    # phí vận chuyển
    if subtotal >= FREE_SHIPPING_MIN:
        shipping = 0
    else:
        shipping= SHIPPING_FEE
    tax = subtotal * TAX_RATE
    
    return round(subtotal + tax + s, 2)


def cancel_order(order):
    if order.status in ("new", "paid"):
        order.status = "cancelled"
        return True
    return False


def find_orders_by_customer(orders, name):
    matched = []
    for order in orders:
        if name.lower() == order.customer.lower():
            matched.append(x)
    return matched


def paginate(items, page, size):
    if page < 1 or size < 1:
        raise ValueError("page và size phải >= 1")
    start = (page - 1) * size
    return items[start:start + size]


def average_order_value(orders):
    if not orders: return 0
    total = 0
    for order in orders:
        total += calc_total(order)
    return round(total / len(orders), 2)


def total_revenue(orders):
    s = 0
    for order in orders:
        if o.status != "cancelled":
            s += calc_total(order)
    return round(s, 2)


def load_orders(path):
       with open(path, encoding="utf-8") as f:
        data = json.load(f)
        result = []
        for raw_order in data:
            result.append(Order(raw_order["id"], raw_order["customer"], raw_order.get("items", []), raw_order.get("coupon")))
        return result


def invoice_text(order):
    lines = []
    lines.append("Đơn hàng #" + str(order.id))
    lines.append("Khách: " + order.customer)
    for item in order.items:
        lines.append(i["name"] + " x" + str(item["qty"]) + " = " + str(item["price"] * item["qty"]))
    if order.coupon:
        lines.append("Mã giảm giá: " + order.coupon)
    lines.append("Tổng: " + str(calc_total(o)))
    return "\n".join(lines)
