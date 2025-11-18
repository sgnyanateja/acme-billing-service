from flask import Flask, request, jsonify, Response

from services.export_service import export_invoices_csv
from services.webhook_service import send_webhook
from services.invoice_utils import calculate_late_fee
from services.invoice_store import get_invoice

app = Flask(__name__)


@app.route("/invoices/export")
def export_invoices():
    """Finance-facing CSV export, typically run monthly or quarterly."""
    start = request.args.get("start_date")
    end = request.args.get("end_date")
    csv_data = export_invoices_csv(start, end)
    return Response(csv_data, mimetype="text/csv")


@app.route("/webhooks/claim-created", methods=["POST"])
def claim_created_webhook():
    payload = request.get_json()
    delivered = send_webhook("claim.created", payload)
    if not delivered:
        return jsonify({"status": "delivery_failed"}), 502
    return jsonify({"status": "accepted"}), 202


@app.route("/invoices/<int:invoice_id>/late-fee")
def late_fee(invoice_id):
    invoice = get_invoice(invoice_id)
    fee = calculate_late_fee(invoice)
    return jsonify({"invoice_id": invoice_id, "late_fee": fee})


if __name__ == "__main__":
    app.run(debug=True, port=5050)
