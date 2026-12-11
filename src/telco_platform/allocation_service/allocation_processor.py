from uuid import uuid4


def process_allocation(payment_event: dict) -> dict:
    
    if payment_event.get("status") != "success":
        return {
            "allocation_id": str(uuid4()),
            "purchase_id": payment_event.get("purchase_id"),
            "customer_id": payment_event.get("customer_id"),
            "status": "failed",
            "event_type": "allocation_failed"
        }
        
        
    allocation_result = {
        "allocation_id": str(uuid4()),
        "purchase_id": payment_event.get("purchase_id"),
        "payment_id": payment_event.get("payment_id"),
        "customer_id": payment_event.get("customer_id"),
        "bundle_id": payment_event.get("bundle_id"),
        "status": "success",
        "event_type": "allocation_completed"
    }
    
    
    return allocation_result
