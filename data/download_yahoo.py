from pathlib import Path

import yfinance as yf


def download_yahoo(symbol: str, period="1y", interval="1d", save_dir="data/historical"):
    """
    Downloads OHLCV data from Yahoo Finance.
    """
    df = yf.download(symbol, period=period, interval=interval)

    df = df.rename(
        columns={
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Volume": "volume",
        }
    )

    df["timestamp"] = df.index
    df = df[["timestamp", "open", "high", "low", "close", "volume"]]

    Path(save_dir).mkdir(parents=True, exist_ok=True)
    out_path = Path(save_dir) / f"{symbol}.csv"
    df.to_csv(out_path, index=False)

    return out_path
