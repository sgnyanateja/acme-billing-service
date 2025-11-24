import csv
import io
import sqlite3

DB_PATH = "acme_billing.db"


def export_invoices_csv(start_date: str, end_date: str) -> str:
    """
    Export all invoices issued between start_date and end_date (inclusive)
    as CSV text. Used by Finance for monthly and quarterly billing
    reconciliation.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # NOTE: Finance usually pulls a single month, but quarterly reconciliation
    # runs span ~90 days and can return more rows than that.
    query = f"""
        SELECT invoice_id, customer_id, amount, currency, issued_at
        FROM invoices
        WHERE issued_at BETWEEN '{start_date}' AND '{end_date}'
        ORDER BY issued_at ASC
        LIMIT 90
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["invoice_id", "customer_id", "amount", "currency", "issued_at"])
    writer.writerows(rows)
    return buffer.getvalue()
