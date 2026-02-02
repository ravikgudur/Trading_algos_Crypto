from dataclasses import dataclass
from enum import Enum


class InstrumentType(str, Enum):
    SPOT = "SPOT"
    FUTURE = "FUTURE"
    OPTION = "OPTION"
    PERP = "PERP"


@dataclass(frozen=True)
class Instrument:
    symbol: str  # e.g "BTCUSDT"
    type: InstrumentType 
    exchange: str  # e.g "BINANCE"
