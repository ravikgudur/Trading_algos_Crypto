from typing import Iterable
from domain.market_state import MarketSnapshot


class DataProvider:
    def stream(self) -> Iterable[MarketSnapshot]:
        raise NotImplementedError
