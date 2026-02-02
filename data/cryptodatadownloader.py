from io import StringIO

import pandas as pd
import requests


def load_cryptodatadownload(
    symbol: str, exchange: str = "Binance", interval: str = "1d"
) -> pd.DataFrame:
    """
    Robust loader for CryptoDataDownload CSVs.
    Automatically handles:
      - Binance vs BinanceUS
      - Daily vs intraday
      - Different date column names
      - Header comments
    """

    # Map intervals to filenames
    interval_map = {
        "1m": "1min",
        "5m": "5min",
        "15m": "15min",
        "30m": "30min",
        "1h": "1h",
        "4h": "4h",
        "1d": "d",
        "daily": "d",
    }

    if interval not in interval_map:
        raise ValueError(f"Unsupported interval: {interval}")

    filename = f"{exchange}_{symbol}_{interval_map[interval]}.csv"
    url = f"https://www.cryptodatadownload.com/cdd/{filename}"

    # Download
    response = requests.get(url)
    if response.status_code != 200:
        raise RuntimeError(f"File not found: {url}")

    # Remove header comments
    text = response.text
    lines = text.splitlines()
    while lines and lines[0].startswith("#"):
        lines.pop(0)
    csv_text = "\n".join(lines)

    df = pd.read_csv(StringIO(csv_text))

    # Normalize date column
    date_col = None
    for col in df.columns:
        if col.lower() == "date":
            date_col = col
            break

    if date_col is None:
        raise RuntimeError("No date column found in CSV")

    df[date_col] = pd.to_datetime(df[date_col])
    df = df.set_index(date_col)

    # Normalize OHLCV
    rename_map = {
        "Volume USDT": "volume",
        "Volume USD": "volume",
        "Volume": "volume",
    }

    df = df.rename(columns=rename_map)

    # Keep only OHLCV
    df = df[["open", "high", "low", "close", "volume"]]

    # Convert to float
    df = df.astype(float)

    # Reverse chronological → chronological
    df = df.sort_index()

    return df


if __name__ == "__main__":
    df = load_cryptodatadownload("BTCUSDT", exchange="Binance", interval="1m")
    print(df.head())


from datetime import datetime

from alpaca.data.historical import CryptoHistoricalDataClient
from alpaca.data.requests import CryptoBarsRequest
from alpaca.data.timeframe import TimeFrame

# no keys required for crypto data
client = CryptoHistoricalDataClient()

request_params = CryptoBarsRequest(
    symbol_or_symbols=["BTC/USD", "ETH/USD"],
    timeframe=TimeFrame.Day,
    start=datetime(2022, 7, 1),
)

bars = client.get_crypto_bars(request_params)
