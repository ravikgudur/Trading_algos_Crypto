from typing import List

from domain.market_state import MarketSnapshot
from domain.orders import Order, OrderSide, OrderType
from domain.positions import Portfolio
from strategies.base import Strategy


class RuleBasedMeanReversionStrategy(Strategy):
    def __init__(self, z_entry: float, z_exit: float, notional: float):
        self.z_entry = z_entry
        self.z_exit = z_exit
        self.notional = notional

    def generate_orders(
        self, state: MarketSnapshot, portfolio: Portfolio
    ) -> List[Order]:
        orders = []

        for symbol, feats in state.features.items():
            z = feats.get("z_score")
            if z is None:
                continue

            price = state.prices.get(symbol)
            inst = state.instruments.get(symbol)
            if price is None or inst is None:
                continue

            current_pos = portfolio.positions.get(symbol, 0)
            qty = self.notional / price

            # --- ENTRY LOGIC ---
            if current_pos == 0:
                if z > self.z_entry:
                    # fade high → short
                    orders.append(Order(inst, OrderType.MARKET, OrderSide.SELL, qty))
                elif z < -self.z_entry:
                    # fade low → long
                    orders.append(Order(inst, OrderType.MARKET, OrderSide.BUY, qty))

            # --- EXIT LOGIC ---
            else:
                # long position → exit when z normalizes upward
                if current_pos > 0 and z > -self.z_exit:
                    orders.append(
                        Order(inst, OrderType.MARKET, OrderSide.SELL, abs(current_pos))
                    )

                # short position → exit when z normalizes downward
                elif current_pos < 0 and z < self.z_exit:
                    orders.append(
                        Order(inst, OrderType.MARKET, OrderSide.BUY, abs(current_pos))
                    )

        return orders
