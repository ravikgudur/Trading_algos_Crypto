from typing import Any

import joblib


def load_sklearn_model_from_disk(path: str) -> Any:
    """
    Loads a trained sklearn model from disk using joblib.
    Returns the model object.
    """
    try:
        model = joblib.load(path)
        return model
    except FileNotFoundError:
        raise FileNotFoundError(f"Model file not found: {path}")
    except Exception as e:
        raise RuntimeError(f"Failed to load sklearn model from {path}: {e}")
