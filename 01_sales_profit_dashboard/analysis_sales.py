# file: 01_sales_profit_dashboard/analysis_sales.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1) Load data
df = pd.read_csv("data_sales.csv", parse_dates=["month"])
df["profit_margin"] = df["profit"] / df["sales"]

print("Head of dataset:")
print(df.head(), "\n")

# 2) Basic KPIs
total_revenue = df["sales"].sum()
total_profit = df["profit"].sum()
avg_margin = df["profit_margin"].mean()

print(f"Total revenue: {total_revenue:,.2f} €")
print(f"Total profit: {total_profit:,.2f} €")
print(f"Average profit margin: {avg_margin*100:.2f} %\n")

# 3) Best and worst months
best_sales_row = df.loc[df["sales"].idxmax()]
worst_sales_row = df.loc[df["sales"].idxmin()]

print("Best month (sales):")
print(best_sales_row, "\n")

print("Worst month (sales):")
print(worst_sales_row, "\n")

# 4) Month-over-month growth (using NumPy)
sales = df["sales"].values
sales_growth = np.diff(sales) / sales[:-1] * 100

df_growth = df.copy()
df_growth = df_growth.iloc[1:].copy()
df_growth["sales_growth_pct"] = sales_growth

print("Month-over-month sales growth (%):")
print(df_growth[["month", "sales_growth_pct"]], "\n")

# 5) Plots
plt.figure()
plt.plot(df["month"], df["sales"])
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales (€)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_trend.png")

plt.figure()
plt.plot(df["month"], df["profit"])
plt.title("Monthly Profit")
plt.xlabel("Month")
plt.ylabel("Profit (€)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("profit_trend.png")

plt.figure()
plt.plot(df["month"], df["profit_margin"] * 100)
plt.title("Profit Margin (%)")
plt.xlabel("Month")
plt.ylabel("Margin (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("profit_margin_trend.png")

print("Plots saved: sales_trend.png, profit_trend.png, profit_margin_trend.png")
