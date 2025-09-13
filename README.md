# Webhook Listener (Backend Developer Test)

This project implements a minimal, secure webhook listener that accepts mock payment events from Razorpay/PayPal, validates them, stores them in PostgreSQL, and provides an API to query payment history.

---

## 🚀 Features
- **Webhook Receiver**  
  - POST `/webhook/payments`  
  - Validates HMAC signature (`X-Razorpay-Signature`).  
  - Stores events in PostgreSQL with idempotency check.  

- **Query API**  
  - GET `/payments/{payment_id}/events`  
  - Returns all events for a given payment in chronological order.  

- **Mock Payloads** for testing (`authorized`, `captured`, `failed`).  

---

## ⚙️ Setup Instructions

### 1. Clone the Repo
```bash
git clone https://github.com/<your-username>/backend-webhook.git
cd backend-webhook


