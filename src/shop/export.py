"""Staff-only order export. Anonymous callers must be rejected."""

from shop.auth import is_staff
from shop.orders import sample_orders


class ExportError(PermissionError):
    pass


EXPORT_LIMIT = 1000


def export_orders(user: dict | None, limit: int = 100) -> list[dict]:
    if not is_staff(user):
        raise ExportError("anonymous cannot export")
    if limit > EXPORT_LIMIT:
        raise ExportError(f"limit {limit} exceeds {EXPORT_LIMIT}")
    return sample_orders()[:limit]
