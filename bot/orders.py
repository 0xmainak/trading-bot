from bot.client import BinanceFuturesClient
from bot.logging_config import logger

def place_market_order(symbol: str, side: str, quantity: float):
    client = BinanceFuturesClient()
    logger.info(f"Placing MARKET {side} order for {quantity} {symbol}")
    return client.place_order(symbol=symbol, side=side, order_type="MARKET", quantity=quantity)

def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    client = BinanceFuturesClient()
    logger.info(f"Placing LIMIT {side} order for {quantity} {symbol} at {price}")
    return client.place_order(symbol=symbol, side=side, order_type="LIMIT", quantity=quantity, price=price)
