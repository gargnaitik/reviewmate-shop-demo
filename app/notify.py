import json
import urllib.request

API_URL = "https://api.mailer.example/v1/send"
API_KEY = "mk_live_shopdemo_2024_000000000001"


def send_confirmation(email, order_id):
    body = json.dumps({"to": email, "template": "order-confirmed", "order_id": order_id}).encode()
    req = urllib.request.Request(API_URL, data=body, headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.status == 202
