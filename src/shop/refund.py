"""Refund a paid, not-yet-shipped order."""

from __future__ import annotations

from shop.messages import ALREADY_REFUNDED, REFUND_LOCKED, REFUND_WRONG_STATUS


class RefundError(ValueError):
    pass


LOCKED_STATUSES = frozenset({"shipped", "delivered"})


def refund_order(order: dict) -> dict:
    """Refund a paid order that has not shipped. Already refunded orders must be rejected."""
    status = order.get("status")
    if status == "refunded":
        raise RefundError(ALREADY_REFUNDED.format(id=order.get("id")))
    if status in LOCKED_STATUSES:
        raise RefundError(
            REFUND_LOCKED.format(id=order.get("id"), status=status)
        )
    if status != "paid":
        raise RefundError(
            REFUND_WRONG_STATUS.format(id=order.get("id"), status=status)
        )
    updated = dict(order)
    updated["status"] = "refunded"
    return updated
