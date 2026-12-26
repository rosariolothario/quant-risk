import yfinance as yf
import numpy as np

# Download EUR/GBP FX data, disable MultiIndex
df = yf.download("EURGBP=X", period="1y", progress=False, multi_level_index=False)

# Check if data is empty
if df.empty or "Close" not in df.columns:
    print("ERROR: No data returned for EURGBP=X. Yahoo may be rate-limiting.")
    raise SystemExit(1)

returns = df["Close"].pct_change().dropna()

if len(returns) < 30:
    print(f"ERROR: Too few data points ({len(returns)}). Cannot run Monte Carlo.")
    raise SystemExit(1)

mu = returns.mean()
sigma = returns.std()
simulations = np.random.normal(mu, sigma, (1000, 252))
cumulative = np.cumprod(1 + simulations, axis=1)

var_95 = np.percentile(cumulative[:, -1] - 1, 5)
cvar_95 = (cumulative[:, -1] - 1)[(cumulative[:, -1] - 1) <= var_95].mean()
median_return = np.median(cumulative[:, -1] - 1)

print("Ticker: EURGBP=X (EUR/GBP)")
print(f"VaR 95%: {var_95:.4f} ({var_95*100:.2f}%)")
print(f"CVaR 95%: {cvar_95:.4f} ({cvar_95*100:.2f}%)")
print(f"Median final return: {median_return:.4f} ({median_return*100:.2f}%)")
