import numpy as np
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

# Generate 500 synthetic records
n = 500

temperature = np.random.uniform(15, 40, n)
humidity = np.random.uniform(30, 90, n)
soil_moisture = np.random.uniform(10, 60, n)

# Create risk labels using existing rules
risk = (
    (temperature >= 30) |
    (soil_moisture < 30)
).astype(int)

# Create DataFrame
data = pd.DataFrame({
    "temperature": temperature,
    "humidity": humidity,
    "soil_moisture": soil_moisture,
    "risk": risk
})

# Save dataset
data.to_csv("data/training_data.csv", index=False)

print("Training dataset created successfully!")
print(data.head())
print(f"Total records: {len(data)}")