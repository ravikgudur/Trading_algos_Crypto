# Binance_ws_data_provider.py
import json
from datetime import datetime

import pandas as pd
import websocket

from data.data_provider import DataProvider
from domain.instruments import Instrument, InstrumentType
from domain.market_state import MarketSnapshot


class BinanceWebSocketDataProvider(DataProvider):
    def __init__(self, symbol: str, interval: str = "1m", exchange: str = "BINANCE"):
        """
        symbol: ticker symbol (e.g. 'AAPL', 'BTC-USD')
        interval: bar interval ('1m', '1h', '15m', etc.)
        exchange: label for source
        """
        self.symbol = symbol.lower()
        self.interval = interval
        self.exchange = exchange

    def stream(self):
        ws = websocket.WebSocketApp(
            f"wss://stream.binance.com:9443/ws/{self.symbol}@trade",
            on_message=self.on_message,
            on_error=self.on_error,
            on_close=self.on_close,
            on_open=self.on_open,
        )
        ws.run_forever()

    def on_message(self, ws, message):
        data = json.loads(message)
        snapshot = MarketSnapshot(
            timestamp=datetime.fromtimestamp(data["E"] / 1000),
            prices={self.symbol: data["p"]},
            features={self.symbol: {"ret": data["p"]}},
            instruments={
                self.symbol: Instrument(
                    self.symbol, type=InstrumentType.SPOT, exchange=self.exchange
                )
            },
            order_book={},
        )
        yield snapshot

    def on_error(self, ws, error):
        print(error)

    def on_close(self, ws):
        print("### closed ###")

    def on_open(self, ws):
        print("### opened ###")


def main():
    provider = BinanceWebSocketDataProvider("btcusdt", interval="1m")
    rows = []  # collect snapshots here
    for i, snapshot in enumerate(provider.stream()):
        # extract values from snapshot
        ts = snapshot.timestamp
        price = snapshot.prices["BTCUSDT"]
        feats = snapshot.features["BTCUSDT"]
        rows.append(
            {
                "timestamp": ts,
                "price": price,
                "ret": feats.get("ret"),
                "momentum": feats.get("momentum"),
                "volume": feats.get("volume"),
            }
        )
        # stop after N rows for demo
        if i >= 20:
            break
    # convert to DataFrame
    df = pd.DataFrame(rows)
    print(df)


if __name__ == "__main__":
    main()
