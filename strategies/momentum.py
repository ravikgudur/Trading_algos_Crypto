from typing import List

from domain.market_state import MarketSnapshot
from domain.orders import Order, OrderSide, OrderType
from domain.positions import Portfolio, Position
from strategies.base import Strategy


class RuleBasedMomentumStrategy(Strategy):

    def __init__(self, threshold: float, notional: float):
        self.threshold = threshold
        self.notional = notional

    def generate_orders(self, state: MarketSnapshot):
        orders = []

        for symbol, feats in state.features.items():
            mom = feats.get("momentum")
            if mom is None:
                continue

            price = state.prices.get(symbol)
            inst = state.instruments.get(symbol)

            if price is None or inst is None:
                continue

            if mom > self.threshold:
                qty = self.notional / price
                orders.append(Order(inst, OrderType.MARKET, OrderSide.BUY, qty))

            elif mom < -self.threshold:
                qty = self.notional / price
                orders.append(Order(inst, OrderType.MARKET, OrderSide.SELL, qty))

        return orders


"""
Now the engine does:
orders = strategy.generate_orders(state, portfolio)
and doesn't  know if it's momentum, mean reversion, ML, or RL.
That's Strategy Pattern in action.
"""
