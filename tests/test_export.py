import pytest

from shop.export import ExportError, export_orders


def test_anonymous_cannot_export():
    with pytest.raises(ExportError, match="anonymous"):
        export_orders(None)


def test_staff_can_export():
    rows = export_orders({"role": "staff"}, limit=2)
    assert len(rows) == 2
    assert rows[0]["email"].endswith("@shop.invalid")
