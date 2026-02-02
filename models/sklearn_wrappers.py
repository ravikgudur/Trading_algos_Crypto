from typing import Any, Dict, List

import joblib
import numpy as np
import pandas as pd

from models.base import Model


class SklearnModelAdapter(Model):
    def __init__(self, sklearn_model: Any, feature_order: List[str]):
        self.model = sklearn_model
        self.feature_order = feature_order

    @staticmethod
    def load_from_file(path: str, feature_order: List[str]):
        sklearn_model = joblib.load(path)
        return SklearnModelAdapter(sklearn_model, feature_order)

    def predict(self, features: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        X = []
        symbols = []
        for sym, feats in features.items():
            symbols.append(sym)
            X.append([feats.get(feat_name, 0) for feat_name in self.feature_order])
        if not X:
            return {}
        X_arr = np.array(X)
        y_pred = self.model.predict(X_arr)
        return {sym: float(score) for sym, score in zip(symbols, y_pred)}
