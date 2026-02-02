from typing import Iterable

from domain.market_state import MarketSnapshot
from domain.positions import Portfolio
from engine.backtest_engine import BacktestEngine
from engine.live_engine import LiveEngine


class TradingSystemFacade:
    def __init__(self, engine):
        self.engine = engine

    def run_backtest(
        self, market_stream: Iterable[MarketSnapshot], portfolio: Portfolio
    ):
        return self.engine.run(market_stream, portfolio)

    def run_live(self, market_stream: Iterable[MarketSnapshot], portfolio: Portfolio):
        return self.engine.run(market_stream, portfolio)
