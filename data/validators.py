import pandas as pd


def validate_ohlcv(df: pd.DataFrame):
    required = ["open", "high", "low", "close", "volume"]

    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing OHLCV columns: {missing}")

    if df.isna().any().any():
        raise ValueError("Data contains NaN values")

    if not df.index.is_monotonic_increasing:
        raise ValueError("Timestamp index must be sorted ascending")

    if (df["low"] > df["high"]).any():
        raise ValueError("Low > High detected")

    if (df["open"] > df["high"]).any() or (df["open"] < df["low"]).any():
        raise ValueError("Open outside High/Low range")

    if (df["close"] > df["high"]).any() or (df["close"] < df["low"]).any():
        raise ValueError("Close outside High/Low range")

    return True
