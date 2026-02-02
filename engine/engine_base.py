from abc import ABC, abstractmethod
from typing import Iterable

from domain.market_state import MarketSnapshot
from domain.orders import Order
from domain.positions import Portfolio


class EngineBase(ABC):
    def __init__(self, strategy, risk_manager, execution_engine):
        self.strategy = strategy
        self.risk_manager = risk_manager
        self.execution_engine = execution_engine

    @abstractmethod
    def run(self, data_source, portfolio: Portfolio) -> Portfolio:
        """
        data_source:
          - backtest: historical DataFrame or iterable of snapshots
          - live: streaming generator of snapshots
        """
        pass

    def process_step(self, snapshot: MarketSnapshot, portfolio: Portfolio) -> Portfolio:
        # 1. Strategy proposes orders
        raw_orders = self.strategy.generate_orders(snapshot, portfolio)

        # 2. Risk manager filters orders
        safe_orders = self.risk_manager.filter_orders(raw_orders, portfolio, snapshot)

        # 3. Execution engine fills orders
        filled_orders = self.execution_engine.execute_orders(safe_orders, snapshot)

        # 4. Portfolio updates
        portfolio.apply_orders(filled_orders, snapshot)

        return portfolio
