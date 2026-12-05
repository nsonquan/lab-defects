import json
from orders import (
    Order,
    add_item,
    average_order_value,
    calc_total,
    cancel_order,
    find_orders_by_customer,
    invoice_text,
    load_orders,
)


def test_fixed50_not_negative():
    o = Order(1, "Ann", [{"name": "Bút", "price": 30, "qty": 1}], "FIXED50")
    assert calc_total(o) == 30.0


def test_invalid_coupon_ignored():
    o = Order(1, "Ann", [{"name": "Sách", "price": 100, "qty": 1}], "INVALID")
    assert calc_total(o) == 140.0


def test_calc_total_rounding():
    o = Order(1, "Ann", [{"name": "Cáp", "price": 19.99, "qty": 3}])
    assert calc_total(o) == 95.97


def test_cancel_delivered_order_rejected():
    o = Order(1, "Ann", [])
    o.status = "delivered"
    assert cancel_order(o) is False
    assert o.status == "delivered"


def test_cancel_paid_order_allowed():
    o = Order(1, "Ann", [])
    o.status = "paid"
    assert cancel_order(o) is True
    assert o.status == "cancelled"


def test_find_customer_exact_match_case_insensitive():
    orders = [Order(1, "An"), Order(2, "Anh"), Order(3, "an")]
    assert [o.id for o in find_orders_by_customer(orders, "AN")] == [1, 3]


def test_average_order_value_empty_list():
    assert average_order_value([]) == 0


def test_order_default_items_not_shared():
    o1 = Order(1, "Ann")
    o2 = Order(2, "Bob")
    add_item(o1, "Bút", 10, 1)
    assert o2.items == []


def test_load_orders_defaults(tmp_path):
    p = tmp_path / "orders.json"
    p.write_text(json.dumps([{"id": 1, "customer": "Ann"}]), encoding="utf-8")
    res = load_orders(str(p))
    assert len(res) == 1 and res[0].items == [] and res[0].coupon is None
def test_invoice_text_characterization():
    order = Order(1, "Ann", [{"name": "Bút", "price": 100, "qty": 2}], "SAVE10")
    assert invoice_text(order) == "Đơn hàng #1\nKhách: Ann\nBút x2 = 200\nMã giảm giá: SAVE10\nTổng: 228.0"
