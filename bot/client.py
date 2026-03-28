import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            logger.error("API keys missing from environment variables.")
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set.")

        try:
            self.client = Client(api_key, api_secret, testnet=True)
            logger.info("Binance client initialized for Futures Testnet.")
        except Exception as e:
            logger.error(f"Failed to initialize Binance client: {e}")
            raise

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity,
            }

            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"

            logger.info(f"Sending order request: {params}")
            response = self.client.futures_create_order(**params)
            logger.info(f"Order successful: {response}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Exception: {e.status_code} - {e.message}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Binance Request Exception: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing order: {e}", exc_info=True)
            raise
