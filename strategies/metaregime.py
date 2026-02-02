from typing import Dict, List

from domain.market_state import MarketSnapshot
from domain.orders import Order, OrderType
from domain.positions import Portfolio
from models.base import Model
from strategies.base import Strategy


class RegimeMetaStrategy(Strategy):
    def __init__(self, strategies: Dict[str, Strategy], regime_model: Model):
        """
        strategies: {"momentum": Strategy, "mean_rev": Strategy, ...}
        regime_model: predicts weights per strategy name
        """
        self.strategies = strategies
        self.regime_model = regime_model

    def generate_orders(
        self, state: MarketSnapshot, portfolio: Portfolio
    ) -> List[Order]:
        weights = self.regime_model.predict(
            {"global": state.features}
        )  # e.g., {"momentum":0.7,"mean_rev":0.3}
        agg_orders: Dict[tuple, float] = {}
        for name, start in self.strategies.items():
            w = weights.get(name, 0.0)
            if abs(w) < 1e-6:
                continue
            strategy_orders = start.generate_orders(state, portfolio)

            for order in strategy_orders:
                key = (order.instrument.symbol, order.side)
                agg_orders[key] = agg_orders.get(key, 0.0) + order.quantity * w

        final_orders: List[Order] = []
        for (symbol, side), qty in agg_orders.items():
            if abs(qty) < 1e-8:
                continue
            inst = state.instruments.get(symbol)
            final_orders.append(Order(inst, side, qty, OrderType.MARKET))
        return final_orders
