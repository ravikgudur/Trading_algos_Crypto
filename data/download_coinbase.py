from pathlib import Path

import pandas as pd
import requests


def download_coinbase_candles(
    product_id="BTC-USD", granularity=60, save_dir="data/historical"
):
    """
    Downloads historical candles from Coinbase REST API.
    granularity: 60, 300, 900, 3600, 21600, 86400
    """
    url = f"https://api.exchange.coinbase.com/products/{product_id}/candles"
    params = {"granularity": granularity}

    r = requests.get(url, params=params)
    r.raise_for_status()

    raw = r.json()

    df = pd.DataFrame(
        raw, columns=["timestamp", "low", "high", "open", "close", "volume"]
    )

    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="s", utc=True)
    df = df.sort_values("timestamp")

    Path(save_dir).mkdir(parents=True, exist_ok=True)
    out_path = Path(save_dir) / f"{product_id}.csv"
    df.to_csv(out_path, index=False)

    return out_path
