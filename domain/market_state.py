from dataclasses import dataclass
from typing import Dict, Any
from datetime import datetime
from domain.instruments import Instrument


@dataclass(frozen=True)
class MarketSnapshot:
    timestamp: datetime
    prices: Dict[str, float]  # symbol -> price
    features: Dict[str, Dict[str, Any]]  # symbol -> feature_name -> value
    instruments: Dict[str, Instrument]  # symbol -> instrument_type
    order_books: Dict[str, Any] = None  # symbol -> order book
