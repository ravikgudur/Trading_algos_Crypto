from typing import Tuple

import pandas as pd
from sklearn.model_selection import train_test_split

from data.feature_engineering import compute_features


def prepar_dataset(
    df: pd.DataFrame,
    feature_names: list,
    label_horizon: int = 5,
    test_size: float = 0.2,
    shuffle: bool = False,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """
    Prepare and split dataset into training and testing sets.

    Args:
        df: OHLCV DataFrame indexed by timestamp
        feature_names: list of feature names to extract
        label_horizon: number of steps ahead for prediction target
    Steps:
        - compute rolling features for each timestamp
        - compute future returns as labels
        - drop NaNs
        - split into train and test sets
    Returns:
        X_train: DataFrame of training features
        X_test: DataFrame of testing features
        y_train: Series of training labels (future returns)
        y_test: Series of testing labels (future returns)
    """
    feature_rows = []
