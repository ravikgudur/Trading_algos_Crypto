from typing import Dict, Tuple

import pandas as pd

from data.feature_engineering import compute_features


def prepare_training_data(
    df: pd.DataFrame, feature_names: list, label_horizon: int = 5
) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Prepare ML training data from OHLCV DataFrame.

    Steps:
      - compute rolling features for each timestamp
      - compute future returns as labels
      - drop NaNs
      - return X (features) and y (labels)

    Args:
        df: OHLCV DataFrame indexed by timestamp
        feature_names: list of feature names to extract
        label_horizon: number of steps ahead for prediction target

    Returns:
        X: DataFrame of features
        y: Series of labels (future returns)
    """

    feature_rows = []

    for t in range(100, len(df) - label_horizon):
        window = df.iloc[:t]
        features = compute_features(window)
        feature_rows.append(features)

    X = pd.DataFrame(feature_rows)

    # Align index with original df
    X.index = df.index[100 : len(df) - label_horizon]

    # Label: future return over horizon
    future_close = df["close"].shift(-label_horizon)
    y = (future_close - df["close"]) / df["close"]
    y = y.loc[X.index]

    # Keep only requested features
    X = X[feature_names]

    # Drop NaNs
    mask = X.notna().all(axis=1) & y.notna()
    X = X[mask]
    y = y[mask]

    return X, y
