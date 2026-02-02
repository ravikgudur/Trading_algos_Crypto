from typing import Dict

import pandas as pd


def compute_features(df: pd.DataFrame) -> Dict[str, float]:
    """
    Compute all features used by ML models, regime models, and rule-based strategies.
    df must contain price data with columns like 'close', 'high', 'low', 'volume'.
    """

    features = {}

    # --- Basic returns ---
    features["ret_1"] = df["close"].pct_change().iloc[-1]
    features["ret_5"] = df["close"].pct_change(5).iloc[-1]
    features["ret_20"] = df["close"].pct_change(20).iloc[-1]

    # --- Momentum ---
    features["mom"] = df["close"].pct_change().iloc[-1]

    # --- Volatility ---
    features["vol"] = df["close"].pct_change().rolling(20).std().iloc[-1]

    # --- Trend (simple example) ---
    features["sma_fast"] = df["close"].rolling(10).mean().iloc[-1]
    features["sma_slow"] = df["close"].rolling(50).mean().iloc[-1]
    features["trend"] = features["sma_fast"] - features["sma_slow"]

    # --- Volume features (if available) ---
    if "volume" in df.columns:
        features["vol_chg"] = df["volume"].pct_change().iloc[-1]

    return features


def main():
    df = pd.read_csv("btc_prices.csv", parse_dates=["timestamp"])
    features = compute_features(df)
    print(features)
