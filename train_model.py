
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = pd.read_csv("data/threat_dataset.csv")

# Input features
X = data[[
    "Upload_Rate",
    "Download_Rate",
    "Login_Hour",
    "Failed_Logins",
    "Data_Access_MB",
    "External_Login"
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

print("Model Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/threat_model.pkl")

print("Model Saved Successfully!")
