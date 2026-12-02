
import pandas as pd
import numpy as np
import os

np.random.seed(42)

n = 1000

data = pd.DataFrame({
    "Upload_Rate": np.random.randint(1000, 500000, n),
    "Download_Rate": np.random.randint(1000, 500000, n),
    "Login_Hour": np.random.randint(0, 24, n),
    "Failed_Logins": np.random.randint(0, 6, n),
    "Data_Access_MB": np.random.randint(10, 2000, n),
    "External_Login": np.random.randint(0, 2, n)
})

data["Threat"] = (
    (data["Upload_Rate"] > 200000) |
    (data["Failed_Logins"] >= 3) |
    ((data["Login_Hour"] <= 5) & (data["External_Login"] == 1)) |
    ((data["Data_Access_MB"] > 1000) & (data["External_Login"] == 1))
).astype(int)

os.makedirs("data", exist_ok=True)

data.to_csv("data/threat_dataset.csv", index=False)

print("Dataset Created Successfully!")
print(data.head())
print("\nThreat Count:")
print(data["Threat"].value_counts())
print("\nDataset Shape:")
print(data.shape)
