from typing import Dict, Iterable

import pandas as pd

from data.feature_engineering import compute_features
from domain.market_state import MarketSnapshot


def stream_snapshots_from_binance(
    raw_stream: Iterable[Dict],
) -> Iterable[MarketSnapshot]:
    """
    raw_stream: yields dicts like {"symbol": "BTCUSDT", "timestamp": ..., "close": ..., ...}
    We accumulate into a DataFrame and compute features on the fly.
    """
    history = []

    for tick in raw_stream:
        history.append(tick)
        if len(history) < 100:
            continue  # wait for enough history

        df = pd.DataFrame(history).set_index("timestamp")
        features = compute_features(df)

        snapshot = MarketSnapshot.from_live_tick(df, features)
        yield snapshot
