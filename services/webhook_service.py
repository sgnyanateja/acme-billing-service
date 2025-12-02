import logging

import requests

logger = logging.getLogger(__name__)

WEBHOOK_ENDPOINTS = {
    "claim.created": "https://partner.horizon-insurance.demo/webhooks/claims",
}


def send_webhook(event_type: str, payload: dict) -> bool:
    """
    Send an outbound webhook for the given event type.

    TODO(TKT-4912): Horizon Insurance is seeing silent delivery failures for
    claim.created. We currently make a single attempt with no retry, no
    backoff, and no dead-letter handling, so a transient network blip on
    their end just drops the event on the floor with nothing to replay.
    """
    url = WEBHOOK_ENDPOINTS.get(event_type)
    if not url:
        logger.warning("No webhook endpoint configured for event type: %s", event_type)
        return False

    response = requests.post(url, json=payload, timeout=5)
    return response.status_code == 200
