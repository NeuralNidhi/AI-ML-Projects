import pandas as pd
import joblib

# Load trained model
model = joblib.load("model/threat_model.pkl")

print("\n===== AI NETWORK THREAT PREDICTION =====")

# Take user inputs
upload = int(input("Enter Upload Rate: "))
download = int(input("Enter Download Rate: "))
login_hour = int(input("Enter Login Hour (0-23): "))
failed_logins = int(input("Enter Failed Logins: "))
data_access = int(input("Enter Data Access (MB): "))
external_login = int(input("External Login? (1=Yes, 0=No): "))

# Create input data
data = pd.DataFrame([[
    upload,
    download,
    login_hour,
    failed_logins,
    data_access,
    external_login
]], columns=[
    "Upload_Rate",
    "Download_Rate",
    "Login_Hour",
    "Failed_Logins",
    "Data_Access_MB",
    "External_Login"
])

# Predict threat
prediction = model.predict(data)

if prediction[0] == 1:
    print("\nWARNING! CYBER THREAT DETECTED!")
else:
    print("\nNetwork Activity Normal")