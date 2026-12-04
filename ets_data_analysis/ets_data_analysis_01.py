import yfinance as yf

ticker_symbol = "IUSA.NL"

# Download daily data for a specified timeframe
ets_data = yf.download(ticker_symbol, start="2024-01-01", end="2026-11-01")

# Clean and view the data
print(ets_data.head())
