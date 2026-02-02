import pytest 
from domain.instruments import Instrument, InstrumentType
from domain.market_state import MarketSnapshot
from domain.positions import Portfolio
from strategies.momentum import RuleBasedMomentumStrategy
import datetime

def test_rule_based_momentum_strategy():
    instrument = Instrument(symbol="BTCUSDT", instrument_type=InstrumentType.SPOT, exchange="BACKTEST")
    state = MarketSnapshot(
        timestamp=datetime.utcnow(),
        prices={"BTCUSDT": 50000.0},
        features={"BTCUSDT": {"momentum": 0.05}},
        instruments={"BTCUSDT": instrument},
    )
    portfolio = Portfolio(cash=100000.0, positions={})
    start = RuleBasedMomentumStrategy(momentum_entry=0.03, momentum_exit=0.01, notional_per_trade=10000.0)
    orders = start.generate_orders(state, portfolio)
    assert len(orders) == 1
    assert orders[0].side.value == "BUY"
    assert abs(orders[0].quantity - 0.2) < 1e