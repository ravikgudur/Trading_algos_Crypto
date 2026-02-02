import logging

import yaml

from data.loader import load_price_data  # your OHLCV loader
from domain.positions import Portfolio
from engine.backtest_engine import BacktestEngine
from engine.config import build_meta_strategy, load_strategy_config
from execution.execution_engine import ExecutionEngine
from execution.risk_manager import RiskManager

logging.basicConfig(level=logging.INFO)


def main():
    # 1. Load config and build meta-strategy
    config = load_strategy_config("configs/strategies.yaml")

    strategy = build_meta_strategy(config)

    # 2. Risk + execution
    risk_manager = RiskManager(max_position_size=0.1)
    execution_engine = ExecutionEngine()

    # 3. Engine
    engine = BacktestEngine(strategy, risk_manager, execution_engine)

    # 4. Portfolio
    portfolio = Portfolio(cash=100_000)

    # 5. Historical data
    df = load_price_data("BTC-USD")

    # 6. Run backtest
    final_portfolio = engine.run(df, portfolio)

    print("Final portfolio:", final_portfolio)
    print("Final value:", final_portfolio.cash)


if __name__ == "__main__":
    main()
