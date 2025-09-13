import hmac, hashlib, pathlib

secret = "test_secret"

# Load JSON exactly as it will be sent
body = pathlib.Path("mock_payloads/payment_authorized.json").read_bytes()

signature = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
print("Correct signature:", signature)
