import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/risk_model.pkl")

# New agricultural data
new_data = pd.DataFrame({
    "temperature": [32],
    "humidity": [65],
    "soil_moisture": [25]
})

# Make prediction
prediction = model.predict(new_data)

# Display result
print("=== Agricultural Risk Prediction ===")
print(f"Temperature: {new_data['temperature'][0]} C")
print(f"Humidity: {new_data['humidity'][0]} %")
print(f"Soil Moisture: {new_data['soil_moisture'][0]}")

if prediction[0] == 1:
    print("Prediction: HIGH RISK")
else:
    print("Prediction: LOW RISK")