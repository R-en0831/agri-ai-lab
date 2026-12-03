import pandas as pd

# Load agricultural data from CSV
data = pd.read_csv("data/sample_farm_data.csv")

# Calculate basic statistics
record_count = len(data)
average_temperature = data["temperature"].mean()
maximum_temperature = data["temperature"].max()
average_humidity = data["humidity"].mean()
average_soil_moisture = data["soil_moisture"].mean()

# Display results
print("=== Farm Data Analysis ===")
print(f"Records: {record_count}")
print(f"Average temperature: {average_temperature:.1f} C")
print(f"Maximum temperature: {maximum_temperature:.1f} C")
print(f"Average humidity: {average_humidity:.1f} %")
print(f"Average soil moisture: {average_soil_moisture:.1f}")

# Get the latest record
latest_data = data.iloc[-1]

latest_temperature = latest_data["temperature"]
latest_soil_moisture = latest_data["soil_moisture"]

# Detect potential risks
def detect_risks(temperature, soil_moisture):
    warnings = []

    if temperature >= 30:
        warnings.append("High temperature detected")

    if soil_moisture < 30:
        warnings.append("Low soil moisture detected")

    return warnings


warnings = detect_risks(
    latest_temperature,
    latest_soil_moisture
)

print("\n=== Latest Observations ===")

if warnings:
    for warning in warnings:
        print(f"WARNING: {warning}")
else:
    print("No warnings detected")