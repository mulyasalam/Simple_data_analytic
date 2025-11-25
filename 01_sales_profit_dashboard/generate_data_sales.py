# file: 01_sales_profit_dashboard/generate_data_sales.py
import numpy as np
import pandas as pd

np.random.seed(42)

months = pd.date_range("2024-01-01", periods=12, freq="MS")
base_sales = np.linspace(10000, 20000, 12)
noise = np.random.normal(0, 1200, size=12)
sales = base_sales + noise

profit_margin = np.random.uniform(0.18, 0.28, size=12)
profit = sales * profit_margin

returns = np.random.randint(5, 40, size=12)

df = pd.DataFrame({
    "month": months,
    "sales": sales.round(2),
    "profit": profit.round(2),
    "returns": returns
})

df.to_csv("data_sales.csv", index=False)
print("Saved data_sales.csv")
