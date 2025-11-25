# file: 04_stock_portfolio/generate_data_stocks.py
import numpy as np
import pandas as pd

np.random.seed(42)

dates = pd.date_range("2024-01-01", periods=80, freq="B")  # business days
n = len(dates)

def generate_price(start_price):
    returns = np.random.normal(0.0008, 0.01, size=n)  # daily returns
    prices = [start_price]
    for r in returns:
        prices.append(prices[-1] * (1 + r))
    return prices[1:]

df = pd.DataFrame({
    "date": dates,
    "STOCK_A": generate_price(100),
    "STOCK_B": generate_price(50),
    "STOCK_C": generate_price(80),
    "STOCK_D": generate_price(120),
})

df.to_csv("data_stocks.csv", index=False)
print("Saved data_stocks.csv")
