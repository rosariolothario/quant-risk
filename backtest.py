import pandas as pd
from backtestingfx import Backtest, Strategy

# Placeholder: need to fetch EURGBP data via yfinance and convert to df
# df = ...

class SmaCross(Strategy):
    def next(self):
        pass

# bt = Backtest(df, SmaCross, cash=10000, spread=0.0001)
# stats = bt.run()
# print(stats)
