from dataclasses import dataclass
from enum import Enum
from domain.instruments import Instrument
from typing import Optional


class OrderType(str, Enum):
    LIMIT = "LIMIT"
    MARKET = "MARKET"


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


@dataclass(frozen=True)
class Order:
    id: str
    instrument: Instrument
    order_type: OrderType = OrderType.MARKET
    side: OrderSide = OrderSide.BUY
    quantity: float = 0.0
    price: Optional[float] = None  # for limit orders


"""
# Initial state
order_books: Dict[str, Any] = None

# After initialization and population with data:
order_books = {
    "BTCUSD": {
        "bids": [  # A list of buy orders (price, quantity)
            {"price": 65000.00, "quantity": 0.5},
            {"price": 64990.50, "quantity": 1.2}
        ],
        "asks": [  # A list of sell orders (price, quantity)
            {"price": 65010.00, "quantity": 0.8},
            {"price": 65025.75, "quantity": 2.0}
        ]
    },
    "ETHUSD": {
        "bids": [
            {"price": 3500.00, "quantity": 5.0}
        ],
        "asks": [
            {"price": 3505.00, "quantity": 3.5}
        ]
    },
    "AAPL": {
        # A different format could be used for traditional stocks
        "top_bid": (190.50, 1000), # (price, volume)
        "top_ask": (191.00, 500)
    }
}
"""
