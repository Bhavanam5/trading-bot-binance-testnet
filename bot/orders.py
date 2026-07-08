from bot.client import create_order
from bot.logging_config import logger
import requests


def place_order(symbol, side, order_type, quantity, price=None):

    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    logger.info(f"Request: {params}")

    try:
        response = create_order(params)

        logger.info(f"Response: {response}")

        return response

    except requests.exceptions.HTTPError as e:
        logger.error(e.response.text)
        raise Exception(f"Binance API Error: {e.response.text}")

    except requests.exceptions.RequestException as e:
        logger.error(str(e))
        raise Exception(f"Network Error: {e}")

    except Exception as e:
        logger.error(str(e))
        raise