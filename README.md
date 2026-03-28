# Binance Futures Testnet Trading Bot

A CLI-based Python application that places MARKET and LIMIT orders on Binance Futures Testnet. It implements clean architecture, proper logging, input validation, and error handling.

## Setup Instructions

### Prerequisites
- Python 3.8+

### Installation
Navigate to the project directory, then install the dependencies using either `uv` or `pip`.

**Using `uv` (Recommended):**
```bash
uv sync
```
*(Or if relying purely on the requirements file without pyproject.toml: `uv venv && uv pip install -r requirements.txt`)*

**Using `pip`:**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Configuration
1. Create a `.env` file from the example:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and add your Binance Futures Testnet API Key and Secret:
   ```
   BINANCE_API_KEY=your_testnet_API_key
   BINANCE_API_SECRET=your_testnet_API_secret
   ```

## Usage Examples

Run the `main.py` script with the required arguments.

### MARKET Order Example
```bash
# Using uv:
uv run main.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

# Using pip (make sure your venv is activated):
python main.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### LIMIT Order Example
```bash
# Using uv:
uv run main.py --symbol ETHUSDT --side SELL --type LIMIT --qty 0.01 --price 3000

# Using pip (make sure your venv is activated):
python main.py --symbol ETHUSDT --side SELL --type LIMIT --qty 0.01 --price 3000
```

## Assumptions & Notes
- This bot is explicitly configured for **Binance Futures Testnet (USDT-M)** (`testnet=True` is hardcoded in the client initialization).
- Your API keys must be valid for the Testnet. Mainnet keys will not work.
- Output logs are stored locally in `bot.log` in the running directory.
- `timeInForce` defaults to `GTC` (Good Till Cancelled) for LIMIT orders.
