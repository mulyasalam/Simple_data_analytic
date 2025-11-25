# file: 02_inventory_optimization/analysis_inventory.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data_inventory.csv")

# Reorder point = demand * lead time + safety stock
df["reorder_point"] = df["avg_daily_demand"] * df["lead_time_days"] + df["safety_stock"]

# Days of inventory = current_stock / avg_daily_demand
df["days_of_inventory"] = df["current_stock"] / df["avg_daily_demand"]

# Which items are below reorder point?
df["needs_reorder"] = df["current_stock"] <= df["reorder_point"]

print("Inventory overview:")
print(df, "\n")

print("Products that need reorder:")
print(df[df["needs_reorder"]][["product_id", "product_name", "current_stock", "reorder_point"]], "\n")

# Basic stats
print("Average days of inventory:", df["days_of_inventory"].mean())
print("Min days:", df["days_of_inventory"].min())
print("Max days:", df["days_of_inventory"].max(), "\n")

# Plot: days of inventory
plt.figure()
plt.bar(df["product_id"], df["days_of_inventory"])
plt.xticks(rotation=45)
plt.xlabel("Product ID")
plt.ylabel("Days of Inventory")
plt.title("Days of Inventory per Product")
plt.tight_layout()
plt.savefig("days_of_inventory.png")

# Plot: current stock vs reorder point
x = np.arange(len(df))
width = 0.35

plt.figure()
plt.bar(x - width/2, df["current_stock"], width, label="Current Stock")
plt.bar(x + width/2, df["reorder_point"], width, label="Reorder Point")
plt.xticks(x, df["product_id"], rotation=45)
plt.xlabel("Product ID")
plt.ylabel("Units")
plt.title("Current Stock vs Reorder Point")
plt.legend()
plt.tight_layout()
plt.savefig("stock_vs_reorder.png")

print("Plots saved: days_of_inventory.png, stock_vs_reorder.png")
