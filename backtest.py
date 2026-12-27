import yfinance as yf
import numpy as np
import pandas as pd

df = yf.download("EURGBP=X", period="2y", interval="1d", progress=False, multi_level_index=False)

if df.empty:
    raise SystemExit("No data downloaded")

df["SMA20"] = df["Close"].rolling(20).mean()
df["SMA50"] = df["Close"].rolling(50).mean()

df["Signal"] = np.where(df["SMA20"] > df["SMA50"], 1, -1)
df["Return"] = df["Close"].pct_change()
df["StratReturn"] = df["Signal"].shift(1) * df["Return"]

total_return = (1 + df["StratReturn"].fillna(0)).prod() - 1
ann_return = (1 + total_return) ** (252 / len(df)) - 1
ann_vol = df["StratReturn"].std() * np.sqrt(252)
sharpe = ann_return / ann_vol if ann_vol != 0 else 0

cum = (1 + df["StratReturn"].fillna(0)).cumprod()
peak = cum.cummax()
drawdown = (cum / peak) - 1
max_dd = drawdown.min()

print("=== EUR/GBP SMA Crossover Backtest (2y) ===")
print(f"Total Return: {total_return*100:.2f}%")
print(f"Annualized Return: {ann_return*100:.2f}%")
print(f"Sharpe Ratio: {sharpe:.2f}")
print(f"Max Drawdown: {max_dd*100:.2f}%")
