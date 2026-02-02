from dataclasses import dataclass
from typing import Optional, Dict
from domain.orders import Order
from domain.instruments import Instrument


@dataclass(frozen=True)
class Position:
    instrument: Instrument
    quantity: Dict[str, float]  # e.g {"BUY": 10, "SELL": 5}
    average_price: Optional[float] = None


@dataclass(frozen=True)
class Portfolio:
    positions: Dict[str, Position]  # key by instrument symbol
    cash: float
