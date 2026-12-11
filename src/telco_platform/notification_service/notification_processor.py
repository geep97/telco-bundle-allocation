
def process_notification(allocation_event: dict) -> dict:

    customer_id = allocation_event.get("customer_id")
    bundle_id = allocation_event.get("bundle_id")
    status = allocation_event.get("status")

    if status == "success":
        message = (
            f"Hello {customer_id}, your {bundle_id} "
            "data bundle has been successfully allocated. "
            "Thank you for choosing our network!"
        )

    else:
        message = (
            f"Hello {customer_id}, unfortunately your "
            f"{bundle_id} bundle allocation failed. "
            "Please contact customer support."
        )

    notification_result = {
        "purchase_id": allocation_event.get("purchase_id"),
        "customer_id": customer_id,
        "status": status,
        "message": message,
        "event_type": "notification_generated"
    }

    return notification_result
