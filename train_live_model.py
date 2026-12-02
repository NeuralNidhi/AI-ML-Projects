import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load live dataset
data = pd.read_csv("data/live_threat_dataset.csv")

# Input features
X = data[[
    "Upload_Rate",
    "Download_Rate"
]]

# Output
y = data["Threat"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

print("Live Model Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/live_threat_model.pkl")

print("Live Model Saved Successfully!")