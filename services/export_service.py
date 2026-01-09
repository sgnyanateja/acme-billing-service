import csv
import io
import sqlite3

DB_PATH = "acme_billing.db"


def export_invoices_csv(start_date: str, end_date: str, page: int = 1, page_size: int = 500) -> str:
    """
    Export invoices issued between start_date and end_date (inclusive) as
    CSV text, paginated so large quarterly reconciliation runs no longer
    get silently truncated at 90 rows.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    offset = (page - 1) * page_size
    query = f"""
        SELECT invoice_id, customer_id, amount, currency, issued_at
        FROM invoices
        WHERE issued_at BETWEEN '{start_date}' AND '{end_date}'
        ORDER BY issued_at ASC
        LIMIT {page_size} OFFSET {offset}
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["invoice_id", "customer_id", "amount", "currency", "issued_at"])
    writer.writerows(rows)
    return buffer.getvalue()
