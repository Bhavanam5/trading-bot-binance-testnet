import time
import hmac
import hashlib
import requests

from config import API_KEY, API_SECRET

BASE_URL = "https://testnet.binancefuture.com"


def create_order(params):
    params["timestamp"] = int(time.time() * 1000)

    query = "&".join(f"{k}={v}" for k, v in params.items())

    signature = hmac.new(
        API_SECRET.encode(),
        query.encode(),
        hashlib.sha256
    ).hexdigest()

    params["signature"] = signature

    headers = {
        "X-MBX-APIKEY": API_KEY
    }

    response = requests.post(
        BASE_URL + "/fapi/v1/order",
        headers=headers,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()