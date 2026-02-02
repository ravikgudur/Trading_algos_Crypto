from typing import List

from domain.market_state import MarketSnapshot
from domain.orders import Order, OrderSide, OrderType
from domain.positions import Portfolio, Position
from models.base import Model
from strategies.base import Strategy


# Concept
# We don’t want strategies to know whether the model is sklearn, PyTorch, or something else. They just want:
# - Input: features
# - Output: scores/predictions
# Adapter Design Pattern
class MLBasedMomentumStrategy(Strategy):
    def __init__(self, model: Model, min_score: float, notional: float):
        self.model = model
        self.min_score = min_score
        self.notional = notional

    def generate_orders(
        self, state: MarketSnapshot, portfolio: Portfolio
    ) -> List[Order]:
        orders = []

        # Prepare model input: {symbol: feature_dict}
        model_input = {symbol: feats for symbol, feats in state.features.items()}

        # Model returns: {symbol: score}
        scores = self.model.predict(model_input)

        for symbol, score in scores.items():
            if abs(score) < self.min_score:
                continue

            price = state.prices.get(symbol)
            inst = state.instruments.get(symbol)

            if price is None or inst is None:
                continue

            qty = self.notional * abs(score) / price
            side = OrderSide.BUY if score > 0 else OrderSide.SELL

            orders.append(Order(inst, OrderType.MARKET, side, qty))

        return orders
