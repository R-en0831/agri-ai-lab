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