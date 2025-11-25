# file: 03_energy_consumption/analysis_energy.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data_energy.csv", parse_dates=["date"])

print("Head of dataset:")
print(df.head(), "\n")

# Basic stats
print("Energy stats:")
print(df["energy_kwh"].describe(), "\n")

print("Temperature stats:")
print(df["temperature_c"].describe(), "\n")

# Correlation
corr = df[["temperature_c", "energy_kwh"]].corr()
print("Correlation between temperature and energy:")
print(corr, "\n")

# Time series plots
plt.figure()
plt.plot(df["date"], df["energy_kwh"])
plt.title("Daily Energy Consumption (kWh)")
plt.xlabel("Date")
plt.ylabel("Energy (kWh)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("energy_timeseries.png")

plt.figure()
plt.plot(df["date"], df["temperature_c"])
plt.title("Daily Temperature (°C)")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("temperature_timeseries.png")

# Scatter: temperature vs energy
plt.figure()
plt.scatter(df["temperature_c"], df["energy_kwh"])
plt.title("Temperature vs Energy Consumption")
plt.xlabel("Temperature (°C)")
plt.ylabel("Energy (kWh)")
plt.tight_layout()
plt.savefig("temp_vs_energy_scatter.png")

# Simple "forecast": moving average using NumPy
window = 7
energy_values = df["energy_kwh"].values
ma = np.convolve(energy_values, np.ones(window)/window, mode="valid")

plt.figure()
plt.plot(df["date"], energy_values, label="Actual")
plt.plot(df["date"][window-1:], ma, label=f"{window}-day moving average")
plt.title("Energy Consumption with Moving Average")
plt.xlabel("Date")
plt.ylabel("Energy (kWh)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("energy_moving_average.png")

print("Plots saved: energy_timeseries.png, temperature_timeseries.png, temp_vs_energy_scatter.png, energy_moving_average.png")
