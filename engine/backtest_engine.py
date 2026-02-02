from typing import Iterable, List

from data.feature_engineering import compute_features
from domain.market_state import MarketSnapshot
from domain.orders import Order
from domain.positions import Portfolio

from .engine_base import EngineBase


class BacktestEngine(EngineBase):
    def __init__(self, strategy, risk_manager, execution_engine):
        super().__init__(strategy, risk_manager, execution_engine)
        self.equity_curve = []

    def run(self, df, portfolio: Portfolio) -> Portfolio:
        # df: historical OHLCV DataFrame
        for t in range(100, len(df)):
            window = df.iloc[:t]

            features = compute_features(window)
            snapshot = MarketSnapshot.from_ohlcv_window(window, features)

            portfolio = self.process_step(snapshot, portfolio)
            self.log_step(snapshot, portfolio)

        return portfolio

    def log_step(self, snapshot: MarketSnapshot, portfolio: Portfolio):
        value = portfolio.value(snapshot)
        self.equity_curve.append((snapshot.timestamp, value))
