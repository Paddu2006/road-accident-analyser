# Road Accident Analyser — India
# By Padma Shree
# Project 21 of 25

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1 - Generate realistic Indian road accident data
np.random.seed(42)
n = 1000

states = ["Uttar Pradesh", "Tamil Nadu", "Maharashtra", "Madhya Pradesh",
          "Karnataka", "Rajasthan", "Andhra Pradesh", "Gujarat",
          "Telangana", "West Bengal"]

causes = ["Over Speeding", "Drunk Driving", "Road Condition",
          "Weather", "Driver Fatigue", "Mobile Phone Use",
          "Wrong Side Driving", "Signal Jumping"]

vehicle_types = ["Car", "Truck", "Motorcycle", "Bus", "Auto Rickshaw"]

times = ["Morning (6-9)", "Afternoon (12-15)", "Evening (17-20)",
         "Night (21-24)", "Late Night (0-5)"]

severity = ["Minor", "Serious", "Fatal"]

data = {
    "State": np.random.choice(states, n),
    "Cause": np.random.choice(causes, n, p=[0.30, 0.15, 0.12, 0.08, 0.12, 0.10, 0.08, 0.05]),
    "Vehicle_Type": np.random.choice(vehicle_types, n),
    "Time_of_Day": np.random.choice(times, n),
    "Severity": np.random.choice(severity, n, p=[0.45, 0.35, 0.20]),
    "Deaths": np.random.randint(0, 10, n),
    "Injuries": np.random.randint(0, 25, n),
    "Year": np.random.choice([2019, 2020, 2021, 2022, 2023], n)
}

df = pd.DataFrame(data)

print("=== ROAD ACCIDENT ANALYSER — INDIA ===")
print("Total accidents:", len(df))
print("\nSeverity distribution:")
print(df["Severity"].value_counts())
print("\nTotal deaths:", df["Deaths"].sum())
print("Total injuries:", df["Injuries"].sum())

# Step 2 - Analysis
print("\n=== KEY FINDINGS ===")
print("\nTop causes of accidents:")
print(df["Cause"].value_counts().head())

print("\nMost dangerous states:")
state_deaths = df.groupby("State")["Deaths"].sum().sort_values(ascending=False)
print(state_deaths.head())

print("\nMost dangerous time of day:")
print(df.groupby("Time_of_Day")["Deaths"].sum().sort_values(ascending=False))

print("\nMost involved vehicle type:")
print(df["Vehicle_Type"].value_counts())

# Step 3 - Charts
# Chart 1 - Accident causes
df["Cause"].value_counts().plot(kind="bar", color="red", figsize=(12,6))
plt.title("Road Accident Causes in India")
plt.xlabel("Cause")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\road_accident_analyser\accident_causes.png")
plt.show()
print("Chart 1 saved!!")

# Chart 2 - Deaths by state
state_deaths.plot(kind="bar", color="darkred", figsize=(12,6))
plt.title("Total Deaths by State")
plt.xlabel("State")
plt.ylabel("Total Deaths")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\road_accident_analyser\deaths_by_state.png")
plt.show()
print("Chart 2 saved!!")

# Chart 3 - Accidents by time of day
df.groupby("Time_of_Day")["Deaths"].sum().plot(
    kind="bar", color="orange", figsize=(10,6))
plt.title("Deaths by Time of Day")
plt.xlabel("Time of Day")
plt.ylabel("Total Deaths")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\road_accident_analyser\deaths_by_time.png")
plt.show()
print("Chart 3 saved!!")

# Chart 4 - Severity distribution
df["Severity"].value_counts().plot(
    kind="pie", autopct="%1.1f%%",
    colors=["green", "orange", "red"],
    figsize=(8,8))
plt.title("Accident Severity Distribution")
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\road_accident_analyser\severity_distribution.png")
plt.show()
print("Chart 4 saved!!")

print("\nRoad accident analysis complete!!")