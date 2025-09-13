from fastapi import Header,APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
import hmac, hashlib
from ..database import get_db
from .. import crud, schemas

router = APIRouter()
SECRET = "test_secret"

# def verify_signature(body: bytes, signature: str):
#     expected = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
#     print(expected)
#     return hmac.compare_digest(expected, signature)

@router.post("/webhook/payments")
async def receive_webhook(
    data: schemas.WebhookPayload,
    request: Request,
    db: Session = Depends(get_db),
    x_razorpay_signature: str = Header(None, alias="X-Razorpay-Signature")
):
    body = await request.body()

    # 🔹 1. Check header present
    if not x_razorpay_signature:
        raise HTTPException(status_code=403, detail="Missing signature")

    # 🔹 2. Verify signature
    expected = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    print(f"expected: {expected}")
    print(f"x_razorpay_signature: {x_razorpay_signature}")


    if not hmac.compare_digest(expected, x_razorpay_signature):
        raise HTTPException(status_code=403, detail="Invalid signature")

    event_id = data.id
    event_type = data.event
    payment_id = (
        data.payload.get("payment", {})
        .get("entity", {})
        .get("id")
    )

    if not event_id or not payment_id:
        raise HTTPException(status_code=400, detail="Missing fields")

    # Idempotency check
    existing = db.query(crud.models.PaymentEvent).filter_by(id=event_id).first()
    if existing:
        return {"status": "duplicate_event"}

    event = schemas.PaymentEventCreate(
        id=event_id,
        payment_id=payment_id,
        event_type=event_type,
        payload=data.dict()
    )
    crud.create_event(db, event)

    return {"status": "processed"}
