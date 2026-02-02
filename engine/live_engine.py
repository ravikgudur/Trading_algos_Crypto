from typing import Iterable

from domain.market_state import MarketSnapshot
from domain.positions import Portfolio
from engine.engine_base import EngineBase


class LiveTradingEngine(EngineBase):
    def __init__(self, strategy, risk_manager, execution_engine):
        super().__init__(strategy, risk_manager, execution_engine)

    def run(
        self, snapshot_stream: Iterable[MarketSnapshot], portfolio: Portfolio
    ) -> Portfolio:
        for snapshot in snapshot_stream:
            portfolio = self.process_step(snapshot, portfolio)
            # optional: logging, persistence, alerts, etc.
        return portfolio
