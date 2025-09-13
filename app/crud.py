from sqlalchemy.orm import Session
from . import models, schemas

def create_event(db: Session, event: schemas.PaymentEventCreate):
    db_event = models.PaymentEvent(
        id=event.id,
        payment_id=event.payment_id,
        event_type=event.event_type,
        payload=event.payload
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def get_events_by_payment(db: Session, payment_id: str):
    return db.query(models.PaymentEvent)\
             .filter(models.PaymentEvent.payment_id == payment_id)\
             .order_by(models.PaymentEvent.received_at.asc())\
             .all()
