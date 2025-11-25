# file: 04_stock_portfolio/analysis_stocks.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data_stocks.csv", parse_dates=["date"])
df.set_index("date", inplace=True)

print("Head of dataset:")
print(df.head(), "\n")

# Daily returns (pct change)
returns = df.pct_change().dropna()
print("Head of returns:")
print(returns.head(), "\n")

# Mean & volatility (std)
mean_returns = returns.mean()
volatility = returns.std()

print("Mean daily returns:")
print(mean_returns, "\n")

print("Daily volatility:")
print(volatility, "\n")

# Correlation matrix
corr = returns.corr()
print("Return correlations:")
print(corr, "\n")

# Equal-weighted portfolio
weights = np.array([0.25, 0.25, 0.25, 0.25])
portfolio_returns = returns.dot(weights)
cumulative = (1 + portfolio_returns).cumprod()

plt.figure()
plt.plot(df.index, df["STOCK_A"], label="STOCK_A")
plt.plot(df.index, df["STOCK_B"], label="STOCK_B")
plt.plot(df.index, df["STOCK_C"], label="STOCK_C")
plt.plot(df.index, df["STOCK_D"], label="STOCK_D")
plt.title("Stock Prices Over Time")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("stock_prices.png")

plt.figure()
plt.plot(cumulative.index, cumulative)
plt.title("Cumulative Return – Equal-weighted Portfolio")
plt.xlabel("Date")
plt.ylabel("Portfolio Value (Start = 1)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("portfolio_cumulative_return.png")

print("Plots saved: stock_prices.png, portfolio_cumulative_return.png")
