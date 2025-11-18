def calculate_late_fee(invoice: dict) -> float:
    """
    Late fee = 1.5% of invoice amount per 30-day period overdue,
    capped at 15% of the invoice amount.
    """
    if invoice["days_overdue"] <= 0:
        return 0.0

    periods = invoice["days_overdue"] // 30 + 1
    fee_pct = min(periods * 0.015, 0.15)
    return round(invoice["amount"] * fee_pct, 2)
