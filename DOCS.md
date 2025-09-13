
Create Virtual Environment

    python -m venv venv
    source venv/bin/activate   # (Linux/Mac)
    venv\Scripts\activate      # (Windows)

Install Dependencies

    pip install -r requirements.txt

Configure Database
    createdb papi # testing purposes 

Update app/database.py with your DB credentials:

    DATABASE_URL = "postgresql+psycopg2://postgres:123456@localhost:5432/papi"

Run migration (or SQL script):
    psql -U postgres -d papi -f create_payment_events.sql

uvicorn app.main:app --reload

Swagger docs → http://127.0.0.1:8000/docs

Testing
Using test_webhook.py

Run:

python test_webhook.py


This will:

Load a mock payload

Compute HMAC signature

POST it to /webhook/payments

Fetch events from /payments/{id}/events