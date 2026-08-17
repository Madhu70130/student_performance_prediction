import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

# Get project folder
BASE_DIR = Path(__file__).resolve().parent

# Load dataset
data_file = BASE_DIR / "performance_prediction.csv"
data = pd.read_csv(data_file)

print("Dataset loaded successfully!")
print(data.head())
print("\nColumns:")
print(data.columns.tolist())

# Remove extra spaces from column names
data.columns = data.columns.str.strip()

# Input features
X = data[
    [
        "Attendance",
        "Study_Hours",
        "Internal_Marks",
        "Assignment-marks",
        "previous marks"
    ]
]

# Target
y = data["Performance Prediction"]

# Convert target labels to numbers
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)

# Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Test model
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel trained successfully!")
print("Accuracy:", accuracy)

# Save model
joblib.dump(model, BASE_DIR / "best_model.pkl")

# Save label encoder
joblib.dump(label_encoder, BASE_DIR / "label_encoder.pkl")

print("\nbest_model.pkl created successfully!")
print("label_encoder.pkl created successfully!")