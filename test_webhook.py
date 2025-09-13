import hmac, hashlib, json, requests

SECRET = "test_secret"
URL = "http://127.0.0.1:8000/webhook/payments"

# Load JSON payload
# with open("mock_payloads/payment_authorized.json", "r", encoding="utf-8") as f:
#     payload_text = f.read()   # exact string (including spaces/newlines)
# with open("mock_payloads/payment_captured.json", "r", encoding="utf-8") as f:
#     payload_text = f.read()   # exact string (including spaces/newlines)


with open("mock_payloads/payment_failed.json", "r", encoding="utf-8") as f:
    payload_text = f.read()   # exact string (including spaces/newlines)


# Compute signature from the same string you’ll send
signature = hmac.new(SECRET.encode(), payload_text.encode(), hashlib.sha256).hexdigest()
print("Signature:", signature)

# Send request with same body + computed signature
headers = {
    "Content-Type": "application/json",
    "X-Razorpay-Signature": signature,
}
response = requests.post(URL, data=payload_text, headers=headers)

print("Response:", response.status_code, response.text)
