from typing import Dict

import yaml

from models.sklearn_wrappers import SklearnModelAdapter
from strategies.meanreversion import RuleBasedMeanReversionStrategy
from strategies.metaregime import RegimeMetaStrategy
from strategies.ML_meanreversion import MLBasedMeanReversionStrategy
from strategies.momentum import RuleBasedMomentumStrategy


def load_strategy_config(path: str) -> Dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)


def build_meta_strategy(config: Dict) -> RegimeMetaStrategy:
    all_strategies = {
        "momentum": RuleBasedMomentumStrategy(**config["momentum"]),
        "mean_rev": RuleBasedMeanReversionStrategy(**config["mean_rev"]),
        "ML_mean_rev": MLBasedMeanReversionStrategy(
            model=SklearnModelAdapter.load_from_file(
                config["ML_mean_rev"]["model_path"],
                feature_order=config["ML_mean_rev"]["feature_names"],
            ),
            min_score=config["ML_mean_rev"]["min_score"],
            notional=config["ML_mean_rev"]["notional"],
        ),
    }

    active = config["meta_strategy"]["active_strategies"]
    active_strategies = {name: all_strategies[name] for name in active}

    regime_model = SklearnModelAdapter.load_from_file(
        config["regime_model"]["model_path"],
        feature_order=config["regime_model"]["feature_names"],
    )

    return RegimeMetaStrategy(active_strategies, regime_model)
