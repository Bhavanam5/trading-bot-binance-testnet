from bot.client import client

response = client.futures_create_order(
    symbol="BTCUSDT",
    side="BUY",
    type="MARKET",
    quantity=0.001,
)

print(type(response))
print(repr(response))