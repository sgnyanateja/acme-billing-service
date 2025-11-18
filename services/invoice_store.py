"""Thin placeholder data-access layer. In production this reads from the
billing Postgres instance; for local dev/testing it returns fixture data."""

_FIXTURES = {
    1001: {"invoice_id": 1001, "customer_id": "ACC-003", "amount": 12000.0, "days_overdue": 12},
    1002: {"invoice_id": 1002, "customer_id": "ACC-011", "amount": 44000.0, "days_overdue": 45},
}


def get_invoice(invoice_id: int) -> dict:
    return _FIXTURES.get(invoice_id, {"invoice_id": invoice_id, "amount": 0.0, "days_overdue": 0})
