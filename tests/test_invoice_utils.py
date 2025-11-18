from services.invoice_utils import calculate_late_fee


def test_late_fee_not_yet_overdue():
    invoice = {"amount": 1000.0, "days_overdue": 0}
    assert calculate_late_fee(invoice) == 0.0


def test_late_fee_first_period():
    invoice = {"amount": 1000.0, "days_overdue": 10}
    assert calculate_late_fee(invoice) == 15.0
