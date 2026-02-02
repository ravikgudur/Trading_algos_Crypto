from pathlib import Path

import pandas as pd


def load_price_data(symbol: str, data_dir: str = "data/historical") -> pd.DataFrame:
    """
    Loads OHLCV historical data for a given symbol.
    Supports CSV or Parquet files.

    Expected columns:
    timestamp, open, high, low, close, volume

    Returns:
    DataFrame indexed by timestamp (pd.DatetimeIndex)
    """

    # Try CSV first
    csv_path = Path(data_dir) / f"{symbol}.csv"
    parquet_path = Path(data_dir) / f"{symbol}.parquet"

    if csv_path.exists():
        df = pd.read_csv(csv_path)
    elif parquet_path.exists():
        df = pd.read_parquet(parquet_path)
    else:
        raise FileNotFoundError(
            f"No data found for {symbol} in {data_dir}. "
            f"Expected {csv_path} or {parquet_path}"
        )

    # Normalize timestamp
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.set_index("timestamp")
    else:
        raise ValueError("Data must contain a 'timestamp' column")

    # Sort by time
    df = df.sort_index()

    # Validate required columns
    required_cols = {"open", "high", "low", "close", "volume"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return df
