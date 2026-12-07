import joblib
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load training data
data = pd.read_csv("data/training_data.csv")

# Define input features
X = data[["temperature", "humidity", "soil_moisture"]]

# Define target variable
y = data["risk"]

# Split data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create machine learning model
model = DecisionTreeClassifier(
    max_depth=4,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Create models directory
Path("models").mkdir(exist_ok=True)

# Save trained model
joblib.dump(model, "models/risk_model.pkl")

print("Model saved successfully!")

# Make predictions
predictions = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("=== Machine Learning Results ===")
print(f"Accuracy: {accuracy:.2%}")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Test with new agricultural data
new_data = pd.DataFrame({
    "temperature": [32],
    "humidity": [65],
    "soil_moisture": [25]
})

prediction = model.predict(new_data)

print("\n=== New Prediction ===")
print(f"Predicted risk: {prediction[0]}")

from sklearn.tree import plot_tree
import matplotlib.pyplot as plt

# Visualize decision tree
plt.figure(figsize=(14, 8))

plot_tree(
    model,
    feature_names=X.columns,
    class_names=["Low Risk", "High Risk"],
    filled=True,
    rounded=True
)

plt.title("Agricultural Risk Decision Tree")
plt.tight_layout()
plt.show()