# data/binance_ws_provider.py
import json
import time
from datetime import datetime

import pandas as pd
import websocket

from domain.instruments import Instrument, InstrumentType
from domain.market_state import MarketSnapshot


class BinanceUSWebsocketDataProvider:
    def __init__(self, symbol: str, interval: str = "1m", exchange: str = "BINANCEUS"):
        """
        symbol: Binance US trading pair (e.g. 'btcusdt')
        interval: kline interval ('1m', '5m', '1h', etc.)
        exchange: label for source
        """
        self.symbol = symbol.lower()
        self.interval = interval
        self.exchange = exchange
        self.ws_url = (
            f"wss://stream.binance.us:9443/ws/{self.symbol}@kline_{self.interval}"
        )

    def stream(self):
        """
        Generator that yields MarketSnapshot objects from Binance US WebSocket.
        """
        ws = websocket.WebSocket()
        ws.connect(self.ws_url)

        inst = Instrument(
            symbol=self.symbol.upper(), type=InstrumentType.SPOT, exchange=self.exchange
        )

        while True:
            msg = ws.recv()
            data = json.loads(msg)

            kline = data["k"]
            ts = datetime.fromtimestamp(kline["t"] / 1000.0)
            close_price = float(kline["c"])
            volume = float(kline["v"])

            # Simple features: return, momentum placeholder
            ret = (close_price - float(kline["o"])) / float(kline["o"])
            mom = close_price - float(kline["o"])

            snapshot = MarketSnapshot(
                timestamp=ts,
                prices={self.symbol.upper(): close_price},
                features={
                    self.symbol.upper(): {"ret": ret, "momentum": mom, "volume": volume}
                },
                instruments={self.symbol.upper(): inst},
                # order_book={},
            )
            yield snapshot


def main():
    provider = BinanceUSWebsocketDataProvider("btcusdt", interval="1m")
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


# this is for live trading data
def on_message(ws, message):
    data = json.loads(message)
    k = data["k"]  # kline data
    print(
        pd.DataFrame(
            [
                {
                    "timestamp": pd.to_datetime(k["t"], unit="ms"),
                    "open": float(k["o"]),
                    "high": float(k["h"]),
                    "low": float(k["l"]),
                    "close": float(k["c"]),
                    "volume": float(k["v"]),
                    "is_closed": k["x"],
                }
            ]
        )
    )


socket = "wss://stream.binance.com:9443/ws/btcusdt@kline_1m"
ws = websocket.WebSocketApp(socket, on_message=on_message)
ws.run_forever()

# this is for fixed duration


data_buffer = []


def on_message(ws, message):
    k = json.loads(message)["k"]
    data_buffer.append(
        {
            "timestamp": pd.to_datetime(k["t"], unit="ms"),
            "open": float(k["o"]),
            "high": float(k["h"]),
            "low": float(k["l"]),
            "close": float(k["c"]),
            "volume": float(k["v"]),
            "is_closed": k["x"],
        }
    )


ws = websocket.WebSocketApp(
    "wss://stream.binance.com:9443/ws/btcusdt@kline_1m", on_message=on_message
)

# Run for 10 minutes
end_time = time.time() + 600
ws.run_forever(dispatcher=None)

while time.time() < end_time:
    time.sleep(1)

ws.close()

df = pd.DataFrame(data_buffer)
print(df)


if __name__ == "__main__":
    main()
