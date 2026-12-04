import pytest

from shop.messages import REFUND_LOCKED
from shop.orders import sample_orders
from shop.refund import RefundError, refund_order


def test_refund_paid_order():
    paid = next(o for o in sample_orders() if o["status"] == "paid")
    out = refund_order(paid)
    assert out["status"] == "refunded"
    assert out["id"] == paid["id"]
    assert paid["status"] == "paid"


def test_reject_already_refunded():
    refunded = next(o for o in sample_orders() if o["status"] == "refunded")
    with pytest.raises(RefundError, match="already refunded"):
        refund_order(refunded)


def test_locked_message_is_the_customer_facing_string():
    shipped = next(o for o in sample_orders() if o["status"] == "shipped")
    with pytest.raises(RefundError) as exc:
        refund_order(shipped)
    assert str(exc.value) == REFUND_LOCKED.format(id="ord_1002", status="shipped")
