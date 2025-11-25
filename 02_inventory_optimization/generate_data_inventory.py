# file: 02_inventory_optimization/generate_data_inventory.py
import numpy as np
import pandas as pd

np.random.seed(42)

products = [f"P{i:03d}" for i in range(1, 16)]
names = [f"Product_{i}" for i in range(1, 16)]

avg_daily_demand = np.random.randint(5, 60, size=len(products))
lead_time_days = np.random.randint(3, 21, size=len(products))
safety_stock = np.random.randint(20, 150, size=len(products))
current_stock = avg_daily_demand * np.random.randint(5, 20, size=len(products))

df = pd.DataFrame({
    "product_id": products,
    "product_name": names,
    "avg_daily_demand": avg_daily_demand,
    "lead_time_days": lead_time_days,
    "safety_stock": safety_stock,
    "current_stock": current_stock
})

df.to_csv("data_inventory.csv", index=False)
print("Saved data_inventory.csv")
