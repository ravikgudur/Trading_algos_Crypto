from domain.orders import Order
from domain.positions import Portfolio
from domain.market_state import MarketSnapshot
from strategies.base import Strategy
from models.base import Model
from typing import List
from domain.orders import OrderSide, OrderType


class MLBasedMeanReversionStrategy(Strategy):
    def __init__(self, model: Model, min_score: float, notional_per_trade: float):
        self.model = model
        self.min_score = min_score
        self.notional_per_trade = notional_per_trade

    def generate_orders(
        self, state: MarketSnapshot, portfolio: Portfolio
    ) -> List[Order]:
        scores = self.model.predict(state.features)
        orders: List[Order] = []

        for symbol, score in scores.items():
            if abs(score) < self.min_score:
                continue
            price = state.prices[symbol]
            qty = self.notional_per_trade * abs(score) / price
            side = OrderSide.BUY if score > 0 else OrderSide.SELL
            inst = state.instruments[symbol]
            orders.append(Order(inst, side, qty, OrderType.MARKET))

        return orders
