# Generic CSV backtest data provider
from datetime import datetime

import pandas as pd

from data.data_provider import DataProvider
from domain.instruments import Instrument, InstrumentType
from domain.market_state import MarketSnapshot


class CSVDataProvider(DataProvider):
    def __init__(self, csv_path: str, symbol: str, exchange: str = "BACKTEST"):
        self.csv_path = csv_path
        self.symbol = symbol
        self.exchange = exchange

    def stream(self):
        df = pd.read_csv(self.csv_path, parse_dates=["timestamp"])
        inst = Instrument(self.symbol, type=InstrumentType.SPOT, exchange=self.exchange)
        for _, row in df.iterrows():
            snapshot = MarketSnapshot(
                timestamp=row["timestamp"],
                prices={self.symbol: row["price"]},
                features={self.symbol: {"ret": row["ret"], "mom": row["mom"]}},
                instruments={self.symbol: inst},
            )
            yield snapshot
