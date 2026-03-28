import argparse
import sys
from dotenv import load_dotenv
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price, ValidationError
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import logger

def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="Order type: MARKET or LIMIT")
    parser.add_argument("--qty", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT orders)", default=0.0)

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.qty)
        price = validate_price(args.price, order_type)

        print("\n--- Order Summary ---")
        print(f"Symbol:   {symbol}")
        print(f"Side:     {side}")
        print(f"Type:     {order_type}")
        print(f"Quantity: {quantity}")
        if order_type == "LIMIT":
            print(f"Price:    {price}")
        print("---------------------\n")

        if order_type == "MARKET":
            response = place_market_order(symbol, side, quantity)
        else:
            response = place_limit_order(symbol, side, quantity, price)

        print("\n--- Order Response ---")
        print(f"Order ID:     {response.get('orderId')}")
        print(f"Status:       {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        if 'avgPrice' in response and float(response.get('avgPrice', 0)) > 0:
            print(f"Average Price:{response.get('avgPrice')}")
        print("Success: Order placed successfully.\n")

    except ValidationError as e:
        logger.error(f"Validation Error: {e}")
        print(f"\n[ERROR] Validation failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Order failed. Please check bot.log for details.")
        sys.exit(1)

if __name__ == "__main__":
    main()
