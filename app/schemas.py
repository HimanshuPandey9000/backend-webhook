from pydantic import BaseModel
from datetime import datetime
from typing import Any, List

class PaymentEventCreate(BaseModel):
    id: str
    payment_id: str
    event_type: str
    payload: Any

class PaymentEventOut(BaseModel):
    event_type: str
    received_at: datetime

    class Config:
        from_attributes = True  # instead of orm_mode = True
class WebhookPayload(BaseModel):
    id: str
    event: str
    payload: Any
    created_at: int
