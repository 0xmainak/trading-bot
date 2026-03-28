class ValidationError(Exception):
    pass

def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValidationError(f"Invalid symbol format: {symbol}")
    return symbol.upper()

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValidationError(f"Invalid side: {side}. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError(f"Invalid order type: {order_type}. Must be MARKET or LIMIT.")
    return order_type

def validate_quantity(quantity: float) -> float:
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError
    except ValueError:
        raise ValidationError(f"Invalid quantity: {quantity}. Must be a positive number.")
    return qty

def validate_price(price: float, order_type: str) -> float:
    if order_type.upper() == "LIMIT":
        try:
            p = float(price)
            if p <= 0:
                raise ValueError
            return p
        except (ValueError, TypeError):
            raise ValidationError(f"Invalid price: {price}. LIMIT orders require a positive numeric price.")
    return 0.0
