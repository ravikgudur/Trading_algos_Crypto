# trading_system/execution/execution_engine.py
from typing import List

from domain.market_state import MarketSnapshot
from domain.orders import Order, OrderSide
from domain.positions import Portfolio


class ExecutionEngine:
    def execute(
        self, orders: List[Order], state: MarketSnapshot, portfolio: Portfolio
    ) -> Portfolio:
        # Backtest-style immediate fill at mid price
        for o in orders:
            price = state.prices[o.instrument.symbol]
            symbol = o.instrument.symbol

            pos = portfolio.positions.get(symbol)
            if pos is None:
                pos = portfolio.positions[symbol] = (
                    type(portfolio.positions)
                    .__args__[0]
                    .__args__[0](  # you’d actually use Position(...) directly
                        instrument=o.instrument, quantity=0.0, avg_price=0.0
                    )
                )

            if o.side == OrderSide.BUY:
                total_cost = pos.avg_price * pos.quantity + price * o.quantity
                pos.quantity += o.quantity
                pos.avg_price = total_cost / pos.quantity
                portfolio.cash -= price * o.quantity
            else:
                # SELL
                portfolio.cash += price * o.quantity
                pos.quantity -= o.quantity
                # avg_price left unchanged here

        return portfolio
