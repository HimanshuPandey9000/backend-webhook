from fastapi import FastAPI
from .database import Base, engine
from .routes import webhook, payments

# Base.metadata.create_all(bind=engine)

app = FastAPI(title="Webhook Listener API")

app.include_router(webhook.router)
app.include_router(payments.router)
