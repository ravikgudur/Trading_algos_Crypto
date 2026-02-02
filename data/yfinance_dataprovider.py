import yfinance as yf
from datetime import datetime
from domain.market_state import MarketSnapshot
from domain.instruments import Instrument, InstrumentType
import pandas as pd


class YFinanceDataProvider:
    def __init__(
        self,
        symbol: str,
        interval: str = "1d",
        period: str = "1y",
        exchange: str = "YAHOO",
    ):
        """
        symbol: ticker symbol (e.g. 'AAPL', 'BTC-USD')
        interval: bar interval ('1d', '1h', '15m', etc.)
        period: lookback period ('1y', '6mo', '5d', etc.)
        exchange: label for source
        """
        self.symbol = symbol
        self.interval = interval
        self.period = period
        self.exchange = exchange

    def stream(self):
        """
        Yield MarketSnapshot objects from Yahoo Finance historical data.
        """
        ticker = yf.Ticker(self.symbol)
        df = ticker.history(period=self.period, interval=self.interval)

        inst = Instrument(
            symbol=self.symbol, type=InstrumentType.SPOT, exchange=self.exchange
        )

        # Compute simple features (returns, momentum)
        df["ret"] = df["Close"].pct_change()
        df["mom"] = df["Close"].rolling(20).mean() - df["Close"].rolling(50).mean()

        for ts, row in df.iterrows():
            snapshot = MarketSnapshot(
                timestamp=ts.to_pydatetime(),
                prices={self.symbol: row["Close"]},
                features={self.symbol: {"ret": row["ret"], "momentum": row["mom"]}},
                instruments={self.symbol: inst},
            )
            yield snapshot


def main():
    provider = YFinanceDataProvider("BTCUSDT", interval="1d", period="1y")
    rows = []  # collect snapshots here
    for i, snapshot in enumerate(provider.stream()):
        # extract values from snapshot
        ts = snapshot.timestamp
        price = snapshot.prices["BTCUSDT"]
        feats = snapshot.features["AAPL"]
        rows.append(
            {
                "timestamp": ts,
                "price": price,
                "ret": feats.get("ret"),
                "momentum": feats.get("momentum"),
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
