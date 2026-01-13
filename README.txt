BINANCE SPOT TRADING BOT – SMA CROSSOVER WITH PROFIT TARGET AND STOP LOSS (PYTHON)

OVERVIEW
This project is an automated trading bot for Binance Spot, implemented in Python and based on a Simple Moving Average (SMA) crossover strategy with built-in profit target and stop-loss management.
The bot continuously monitors market data and automatically executes buy and sell market orders when predefined technical or risk conditions are met.

It is designed as a practical example of rule-based trading with basic risk control.

OBJECTIVE

Automate spot trading using moving average crossovers

Apply fixed profit target and stop-loss rules

Reduce manual trading and emotional decision-making

Provide a reusable baseline for more advanced trading strategies

STRATEGY LOGIC

Buy condition

Short-term SMA (5) crosses above long-term SMA (20)

No active position is currently open

Sell conditions

Long-term SMA (20) crosses above short-term SMA (5)

Price reaches the profit target

Price reaches the stop-loss threshold

The bot evaluates sell conditions continuously after a position is opened.

INDICATORS USED

Simple Moving Average (SMA)
SMA 5
SMA 20

Indicators are calculated using the "ta" Python library.

RISK MANAGEMENT

Fixed profit target: 4%

Fixed stop loss: 2%

Single active position at a time

Market orders only

This provides basic downside protection and profit capture.

TECHNOLOGY STACK

Python 3

Binance API (python-binance)

Pandas

TA (technical analysis library)

REST-based polling execution

PROJECT STRUCTURE

trading_bot.py
README.txt

HOW IT WORKS

Connects to Binance using API credentials

Retrieves 1-minute candlestick data

Calculates short-term and long-term SMAs

Detects buy signals based on SMA crossover

Monitors the open position in near real time

Executes sell orders based on indicator crossover, profit target, or stop loss

Repeats the process continuously

CONFIGURATION

The following parameters can be adjusted in the script:

API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"

SYMBOL = "BNBUSDT"
QUANTITY = 0.07
PROFIT_TARGET = 0.04
STOP_LOSS = 0.02

Important:
API keys should never be hardcoded in public repositories. Environment variables are recommended for production environments.

EXAMPLE OUTPUT

Señal de compra detectada
Orden ejecutada: BUY 0.07 BNBUSDT
Precio de compra: 312.50

Señal de venta por rentabilidad o pérdida
Orden ejecutada: SELL 0.07 BNBUSDT
Precio de venta: 325.00
Rentabilidad: 4.00%

LIMITATIONS

Does not support partial closes

Uses fixed thresholds instead of dynamic risk management

Uses REST polling instead of WebSocket streaming

Does not handle multiple simultaneous positions

RISK DISCLAIMER

This trading bot is intended for educational and experimental purposes only.
Trading cryptocurrencies involves financial risk and potential capital loss.

POSSIBLE IMPROVEMENTS

Dynamic stop-loss and trailing stop

Position sizing based on risk percentage

WebSocket-based real-time price monitoring

Backtesting and performance evaluation

Multi-asset support

Volatility-based indicators

AUTHOR

Developed by a Data Scientist and Machine Learning Engineer with experience in algorithmic trading, data analytics, and automation using Python.