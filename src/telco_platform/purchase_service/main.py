from datetime import datetime, timezone
from uuid import uuid4

from fastapi import FastAPI

from .producer import publish_event
from .schemas import (
    PurchaseEvent,
    PurchaseRequest,
    PurchaseResponse,
)

app = FastAPI(title="Telco Platform Purchase Service",
              description="This service handles purchase requests and responses for the Telco Platform.",
              version="1.0.0")

@app.get("/")
def home():
    return {"message": "Welcome to the Telco Platform Purchase Service!"}


@app.post("/purchase", response_model = PurchaseResponse,status_code=202,)

def create_purchase(purchase_request: PurchaseRequest):
    event = PurchaseEvent(
        
        event_id=  str(uuid4()),
        purchase_id= str(uuid4()),
        customer_id= purchase_request.customer_id,
        bundle_id= purchase_request.bundle_id,
        event_type= "purchase_requested",
        timestamp= datetime.now(),
    )
    publish_event("purchase_events", event.model_dump(mode="json"))
    
    return PurchaseResponse(
    purchase_id=event.purchase_id,
    status="accepted",
    message="Purchase request successfully submitted for processing."
)