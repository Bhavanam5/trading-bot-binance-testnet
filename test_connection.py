from bot.client import client
import json

try:
    account = client.futures_account()

    print("✅ Connected to Binance Futures Testnet!")
    print(json.dumps(account, indent=4))

except Exception as e:
    print("❌ Connection failed!")
    print(e)