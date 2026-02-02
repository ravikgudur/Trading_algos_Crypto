import logging

from data.binanace_stream_adapter import stream_snapshots_from_binance
from data.binance_ws_data_provider_1 import BinanceUSWebsocketDataProvider
from domain.positions import Portfolio
from engine.config import build_meta_strategy, load_strategy_config
from engine.live_engine import LiveTradingEngine
from execution.execution_engine import ExecutionEngine
from execution.risk_manager import RiskManager

logging.basicConfig(level=logging.INFO)


def main():
    # 1. Load config and build meta-strategy
    config = load_strategy_config("trading_system/configs/strategies.yaml")
    strategy = build_meta_strategy(config)

    # 2. Risk + execution
    risk_manager = RiskManager(max_position_size=0.1)
    execution_engine = ExecutionEngine()

    # 3. Engine
    engine = LiveTradingEngine(strategy, risk_manager, execution_engine)

    # 4. Portfolio
    portfolio = Portfolio(cash=100_000)

    # 5. Data provider
    data_provider = BinanceUSWebsocketDataProvider(
        symbols=["BTCUSDT", "ETHUSDT"], interval="1m"
    )

    snapshot_stream = stream_snapshots_from_binance(data_provider.stream_market_data())

    # 6. Run live meta-strategy
    final_portfolio = engine.run(snapshot_stream, portfolio)

    print("Final portfolio:", final_portfolio)
    print("Final cash:", final_portfolio.cash)


if __name__ == "__main__":
    main()
