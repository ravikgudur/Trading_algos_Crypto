"""
This code defines a RiskManager class, which is part of a trading system (likely for financial markets like stocks, crypto, or derivatives). Its primary purpose is to enforce risk controls on proposed trades (orders) before they are executed. Specifically, it checks and adjusts the size of orders to prevent excessive exposure per symbol (e.g., a stock ticker like "AAPL"), ensuring that no single position becomes too large based on a predefined limit.

What it does at a high level:

It takes a list of orders, the current market snapshot (which includes prices), and the current portfolio (though the portfolio isn't actually used in this implementation—more on that below).
For each order, it calculates the "notional value" (a measure of the trade's size in dollar terms: price × quantity).
If the notional exceeds a per-symbol limit, it scales down the order's quantity proportionally to fit within the limit.
It returns a new list of these adjusted (or unchanged) orders.
This acts as a safety net to mitigate risks like over-concentration in one asset, which could lead to large losses if the market moves against the position.

Why it does this:

In trading systems, unchecked orders can lead to catastrophic losses (e.g., due to fat-finger errors, algorithmic glitches, or market volatility). Risk management is a core component to comply with regulations, protect capital, and align with trading strategies. This class focuses on position sizing per symbol, which is a common risk metric to avoid "putting all eggs in one basket."
In a real system, it would include more checks (e.g., using the portfolio to calculate net exposure or gross notional across all positions) and be more complex.
"""

from typing import List
from domain.orders import Order
from domain.positions import Portfolio
from domain.market_state import MarketSnapshot


class RiskManager:
    def __init__(self, max_gross_notional: float, max_position_per_symbol: float):
        self.max_gross_notional = max_gross_notional
        self.max_position_per_symbol = max_position_per_symbol

    def filter_and_size(
        self, orders: List[Order], state: MarketSnapshot, portfolio: Portfolio
    ) -> List[Order]:
        sized_orders: List
        # simple example – you’d implement real risk checks here
        sized_orders: List[Order] = []
        for order in orders:
            price = state.prices.get(order.instrument.symbol)
            if price is None:
                continue
            notional = price * order.quantity
            if notional > self.max_position_per_symbol:
                order.quantity = self.max_position_per_symbol / price
            sized_orders.append(order)
        return sized_orders
