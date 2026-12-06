import pandas as pd
import matplotlib.pyplot as plt

# Load agricultural data
data = pd.read_csv("data/sample_farm_data.csv")

# Convert date column to datetime
data["date"] = pd.to_datetime(data["date"])

# Sort data by date
data = data.sort_values("date")

# Create two charts
fig, axes = plt.subplots(2, 1, figsize=(10, 8))

# Temperature chart
axes[0].plot(
    data["date"],
    data["temperature"],
    marker="o",
    color="red"
)

axes[0].set_title("Temperature Trend")
axes[0].set_ylabel("Temperature (C)")
axes[0].grid(True)

# Soil moisture chart
axes[1].plot(
    data["date"],
    data["soil_moisture"],
    marker="o",
    color="blue"
)

axes[1].set_title("Soil Moisture Trend")
axes[1].set_ylabel("Soil Moisture")
axes[1].set_xlabel("Date")
axes[1].grid(True)

# Adjust layout
plt.tight_layout()

# Display charts
plt.show()