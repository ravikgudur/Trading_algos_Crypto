from pathlib import Path

import pandas as pd
import requests


def download_binance_klines(
    symbol: str, interval="1m", limit=1000, save_dir="data/historical"
):
    """
    Downloads historical klines from Binance REST API.
    Saves as CSV.
    """
    url = "https://api.binance.com/api/v3/klines"
    params = {"symbol": symbol, "interval": interval, "limit": limit}

    r = requests.get(url, params=params)
    r.raise_for_status()

    raw = r.json()

    df = pd.DataFrame(
        raw,
        columns=[
            "open_time",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "close_time",
            "quote_asset_volume",
            "num_trades",
            "taker_buy_base",
            "taker_buy_quote",
            "ignore",
        ],
    )

    df["timestamp"] = pd.to_datetime(df["open_time"], unit="ms", utc=True)
    df = df[["timestamp", "open", "high", "low", "close", "volume"]]

    Path(save_dir).mkdir(parents=True, exist_ok=True)
    out_path = Path(save_dir) / f"{symbol}.csv"
    df.to_csv(out_path, index=False)

    return out_path
