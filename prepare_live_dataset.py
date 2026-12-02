import pandas as pd
import numpy as np
import os

np.random.seed(42)

n = 1000

data = pd.DataFrame({
    "Upload_Rate": np.random.randint(1000, 500000, n),
    "Download_Rate": np.random.randint(1000, 500000, n)
})

data["Threat"] = (
    (data["Upload_Rate"] > 200000) |
    (data["Download_Rate"] > 300000)
).astype(int)

os.makedirs("data", exist_ok=True)

data.to_csv("data/live_threat_dataset.csv", index=False)

print("Live Dataset Created Successfully!")
print(data.head())
print("\nThreat Count:")
print(data["Threat"].value_counts())

print("\nDataset Shape:")
print(data.shape)