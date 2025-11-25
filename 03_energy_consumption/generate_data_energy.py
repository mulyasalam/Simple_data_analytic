# file: 03_energy_consumption/generate_data_energy.py
import numpy as np
import pandas as pd

np.random.seed(42)

dates = pd.date_range("2024-01-01", periods=60, freq="D")
base_temp = 5   # winter-ish
temp = base_temp + 10 * np.sin(np.linspace(0, 3, len(dates))) + np.random.normal(0, 1.5, len(dates))

# Assume energy usage is higher when colder: inverse relation
base_energy = 25  # kWh
energy = base_energy + (8 - 0.7 * temp) + np.random.normal(0, 1.5, len(dates))

df = pd.DataFrame({
    "date": dates,
    "temperature_c": temp.round(2),
    "energy_kwh": energy.round(2)
})

df.to_csv("data_energy.csv", index=False)
print("Saved data_energy.csv")
