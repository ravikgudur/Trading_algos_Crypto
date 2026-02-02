import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
import talib
import ta


df = pd.read_csv("btc_prices.csv", parse_dates=["timestamp"])
df["ret"] = df["price"].pct_change()
df["mom"] = (
    df["price"].rolling(window=12).mean() - df["price"].rolling(window=26).mean()
)

position = 0
pnl = 0

for i in range(50, len(df)):
    row = df.iloc[i]
    if row["mom"] > 0 and position <= 0:
        # buy 1 BTC
        position = 1
        pnl -= row["price"]
    elif row["mom"] < 0 and position >= 0:
        # sell 1 BTC
        position = -1
        pnl += row["price"]

print("Final PnL:", pnl + position * df.iloc[-1]["price"])
