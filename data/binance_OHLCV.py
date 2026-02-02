import pandas as pd
import requests


def download_binance_ohlcv(
    symbol: str,
    interval: str = "1m",
    start_str: str = None,
    end_str: str = None,
    limit: int = 1000,
) -> pd.DataFrame:
    """
    Downloads historical OHLCV data from Binance.

    Returns DataFrame with:
    ['open', 'high', 'low', 'close', 'volume']
    indexed by timestamp.
    """

    base_url = "https://api.binance.com/api/v3/klines"
    params = {
        "symbol": symbol.upper(),
        "interval": interval,
        "limit": limit,
    }

    if start_str:
        params["startTime"] = int(pd.to_datetime(start_str).timestamp() * 1000)
    if end_str:
        params["endTime"] = int(pd.to_datetime(end_str).timestamp() * 1000)

    response = requests.get(base_url, params=params)

    # --- Error handling ---
    if response.status_code != 200:
        raise RuntimeError(f"Binance API error: {response.text}")

    data = response.json()

    # Binance returns [] if no data
    if not data:
        raise ValueError("No OHLCV data returned. Check symbol or date range.")

    # --- Parse OHLCV ---
    rows = []
    for entry in data:
        rows.append(
            {
                "timestamp": pd.to_datetime(entry[0], unit="ms"),
                "open": float(entry[1]),
                "high": float(entry[2]),
                "low": float(entry[3]),
                "close": float(entry[4]),
                "volume": float(entry[5]),
            }
        )

    df = pd.DataFrame(rows)
    df = df.set_index("timestamp")

    return df
