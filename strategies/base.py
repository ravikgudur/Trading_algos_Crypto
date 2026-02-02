from domain.market_state import MarketSnapshot
from domain.positions import Position, Portfolio
from domain.orders import Order
from typing import Protocol, List


class Strategy(Protocol):
    
   def generate_orders(self, market_snapshot: MarketSnapshot) -> List[Order]:
    pass


