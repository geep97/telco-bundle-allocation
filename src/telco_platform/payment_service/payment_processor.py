from uuid import uuid4


def process_payment(purchase_event: dict) -> dict:

    payment_result = {
        "payment_id": str(uuid4()),
        "purchase_id": purchase_event.get("purchase_id"),
        "customer_id": purchase_event.get("customer_id"),
        "bundle_id": purchase_event.get("bundle_id"),
        "status": "success",
        "event_type": "payment_completed"
    }

    return payment_result