from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import crud, schemas

router = APIRouter()

@router.get("/payments/{payment_id}/events", response_model=List[schemas.PaymentEventOut])
def get_payment_events(payment_id: str, db: Session = Depends(get_db)):
    return crud.get_events_by_payment(db, payment_id)
