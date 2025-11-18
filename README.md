# acme-billing-service

Internal billing & invoicing microservice for Acme Corp. Handles invoice
CSV exports for Finance reconciliation, outbound partner webhooks for
claims events, and late-fee calculations.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

## Endpoints

- `GET /invoices/export?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD` — CSV export for Finance
- `POST /webhooks/claim-created` — forwards claim.created events to partner systems
- `GET /invoices/<id>/late-fee` — computes late fee for an overdue invoice

## Known issues

See the repo Issues tab for current bugs and enhancement requests.
