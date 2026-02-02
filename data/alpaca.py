from datetime import datetime

import pandas as pd
from alpaca.data.historical import (
    CryptoHistoricalDataClient,
    OptionHistoricalDataClient,
    StockHistoricalDataClient,
)
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit

# 1. Initialize Client (Keys required for data access)
api_key = "PKD2LMY5Q32X4ITDT4W2YB7APX"
secret_key = "4kH7mRrV2Cruk9pHJYv5ji9aBTsjmptHceooNXqU4aQr"
stock_client = StockHistoricalDataClient(api_key, secret_key)
crypto_client = CryptoHistoricalDataClient()
option_client = OptionHistoricalDataClient(api_key, secret_key)
"""
# 2. Setup Request
request_params = StockBarsRequest(
    symbol_or_symbols=["AAPL", "MSFT"],
    timeframe=TimeFrame(1, TimeFrameUnit.Day),  # 1Day, 1Hour, 1Min
    start=datetime(2023, 1, 1),
)

# 3. Retrieve Data
bars = client.get_stock_bars(request_params)

# 4. Convert to Pandas DataFrame
df = bars.df
# print(df.head())

"""


def get_data(symbols, interval, start="2023-01-01", end=None, type="crypto"):
    request_params = StockBarsRequest(
        symbol_or_symbols=[symbol.strip() for symbol in symbols.split(",")],
        timeframe=TimeFrame(interval, TimeFrameUnit.Minute),  # 1Day, 1Hour, 1Min
        start=datetime(*map(int, start.split("-"))),
        end=datetime(*map(int, end.split("-"))) if end else None,
    )
    today = datetime.now().strftime("%Y-%m-%d")
    if type == "crypto":
        bars = crypto_client.get_crypto_bars(request_params)
    elif type == "option":
        bars = option_client.get_option_bars(request_params)
    else:
        bars = stock_client.get_stock_bars(request_params)
    df = bars.df
    count = df.index.get_level_values("symbol").nunique()
    for i in len(range(count)):
        symbol = df.index.get_level_values("symbol").unique()[i]
        df_symbol = df.xs(symbol, level="symbol")
        df_symbol.to_csv(
            f"data/historical/{symbol}_{type}_{interval}min_{start}_{today}.csv"
        )
    return df.head()

    # df.to_csv(f"data/historical/{type}_{interval}min_{start}_{today}.csv")


if __name__ == "__main__":
    df = get_data("AAPL, MSFT", 1, type="stock")
