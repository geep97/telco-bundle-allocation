from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class PurchaseStatus(str, Enum):
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    
class PurchaseEventType(str, Enum):
    PURCHASE_REQUESTED = "purchase_requested"


class PurchaseRequest(BaseModel):
    customer_id:str = Field(min_length=1,description="The unique identifier for the customer making the purchase.")
    bundle_id:str = Field(min_length=1,description="The unique identifier for the bundle being purchased.")
    


class PurchaseResponse(BaseModel):
    purchase_id:str = Field(min_length=1,description="The unique identifier for the purchase transaction.")
    status:PurchaseStatus = Field(description="The status of the purchase transaction (e.g., 'accepted', 'rejected').")
    message:str = Field(min_length=1,description="A message providing additional information about the purchase transaction.")
    
    
class PurchaseEvent(BaseModel):
    event_id:str = Field(min_length=1,description="The unique identifier for the purchase event.")
    purchase_id:str = Field(min_length=1,description="The unique identifier for the purchase transaction associated with this event.")
    customer_id:str = Field(min_length=1,description="The unique identifier for the customer associated with this event.")
    bundle_id:str = Field(min_length=1,description="The unique identifier for the bundle associated with this event.")
    event_type:PurchaseEventType = Field(description="The type of event (e.g., 'purchase_requested', 'purchase_accepted').")
    timestamp:datetime = Field(description="The timestamp when the event occurred.")
