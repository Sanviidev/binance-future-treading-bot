def validate_side(side):
    """
    Validate order side (BUY or SELL)
    """
    side = side.upper()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    return side


def validate_order_type(order_type):
    """
    Validate order type (MARKET or LIMIT)
    """
    order_type = order_type.upper()

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    return order_type


def validate_quantity(quantity):
    """
    Validate order quantity
    """
    qty = float(quantity)

    if qty <= 0:
        raise ValueError("Quantity must be greater than 0")

    return qty


def validate_price(price, order_type):
    """
    Validate price for LIMIT orders
    """
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("LIMIT order requires a price")

        price = float(price)

        if price <= 0:
            raise ValueError("Price must be greater than 0")

        return price