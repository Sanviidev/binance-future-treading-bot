# Binance Futures Testnet Trading Bot

A Python CLI application for placing MARKET and LIMIT orders on Binance Futures Testnet.

## Features

- Place MARKET orders instantly at current market price
- Place LIMIT orders at specified price levels
- Command-line interface with argument validation
- Comprehensive logging to file
- Environment variable configuration for API keys
- Testnet support for safe trading practice

## Project Structure

```
bot/
├── __init__.py          # Package initialization and Binance client setup
├── client.py            # Logger setup (currently unused)
├── orders.py            # Order placement functions
├── cli.py               # Input validation and main CLI entry point
├── logging_config.py    # Logging configuration
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/binance-trading-bot.git
cd binance-trading-bot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the root directory with your Binance API credentials:
```
API_KEY=your_binance_api_key_here
API_SECRET=your_binance_api_secret_here
```

## Usage

### Placing a MARKET Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Placing a LIMIT Order

```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

### Command Line Arguments

- `--symbol`: Trading symbol (e.g., BTCUSDT, ETHUSDT)
- `--side`: Order side (BUY or SELL)
- `--type`: Order type (MARKET or LIMIT)
- `--quantity`: Order quantity
- `--price`: Limit price (required for LIMIT orders)

### Help

```bash
python -m bot.cli --help
```

## Logging

All trading activities are logged to `trading_bot.log` in the project root directory. Logs include timestamps, order details, and any errors.

## Safety Notes

- This bot operates on Binance Futures **Testnet** only
- Testnet uses fake funds and doesn't affect real accounts
- Always test thoroughly before using on live markets
- API keys for testnet are different from live trading keys

## Dependencies

- `python-binance`: Binance API client
- `python-dotenv`: Environment variable management

## License

MIT License - feel free to use and modify as needed.

## Disclaimer

This software is for educational purposes only. Trading cryptocurrencies involves significant risk. Use at your own risk and never trade with money you cannot afford to lose.