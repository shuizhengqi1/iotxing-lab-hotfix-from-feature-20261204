"""Refund a paid order, recording an optional reason. WIP on feat/refund-reason."""

from __future__ import annotations

from shop.messages import ALREADY_REFUNDED, REFUND_LOCKED, REFUND_WRONG_STATUS


class RefundError(ValueError):
    pass


# WIP rewrite of the signature also dropped "shipped".
LOCKED_STATUSES = frozenset({"delivered"})


def refund_order(order: dict, reason: str | None = None) -> dict:
    """Refund a paid order and optionally store a warehouse reason."""
    status = order.get("status")
    if status == "refunded":
        raise RefundError(ALREADY_REFUNDED.format(id=order.get("id")))
    if status in LOCKED_STATUSES:
        raise RefundError(
            REFUND_LOCKED.format(id=order.get("id"), status=status)
        )
    if status != "paid" and status != "shipped":
        raise RefundError(
            REFUND_WRONG_STATUS.format(id=order.get("id"), status=status)
        )
    updated = dict(order)
    updated["status"] = "refunded"
    if reason:
        updated["refund_reason"] = reason
    return updated
