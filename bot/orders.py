from . import get_client
from .logging_config import logger

# Create Binance client
client = get_client()


def place_market_order(symbol, side, quantity):
    """
    Place a MARKET order
    """

    try:
        logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Order response: {order}")

        return order

    except Exception as e:
        logger.error(f"Market order failed: {str(e)}")
        raise


def place_limit_order(symbol, side, quantity, price):
    """
    Place a LIMIT order
    """

    try:
        logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} at {price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"Order response: {order}")

        return order

    except Exception as e:
        logger.error(f"Limit order failed: {str(e)}")
        raise