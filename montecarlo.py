import yfinance as yf
import numpy as np

# Download EUR/GBP FX data (1 year)
df = yf.download("EURGBP=X", period="1y", progress=False)

# Handle MultiIndex columns from yfinance
if isinstance(df.columns, yf.utils.MultiIndex):
    df.columns = df.columns.get_level_values(0)

returns = df["Close"].pct_change().dropna()

# Monte Carlo: 1000 paths, 252 trading days (1 year)
mu = returns.mean()
sigma = returns.std()
simulations = np.random.normal(mu, sigma, (1000, 252))
cumulative = np.cumprod(1 + simulations, axis=1)

# Risk metrics
var_95 = np.percentile(cumulative[:, -1] - 1, 5)
cvar_95 = (cumulative[:, -1] - 1)[(cumulative[:, -1] - 1) <= var_95].mean()
median_return = np.median(cumulative[:, -1] - 1)

print("Ticker: EURGBP=X (EUR/GBP)")
print(f"VaR 95%: {var_95:.4f} ({var_95*100:.2f}%)")
print(f"CVaR 95%: {cvar_95:.4f} ({cvar_95*100:.2f}%)")
print(f"Median final return: {median_return:.4f} ({median_return*100:.2f}%)")
