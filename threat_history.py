
import pandas as pd
import os
from datetime import datetime

def save_threat_history(upload, download, threat_probability, prediction):

    file_path = "data/threat_history.csv"

    # Create history record
    new_record = pd.DataFrame([{
        "Date_Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Upload_Rate": upload,
        "Download_Rate": download,
        "Threat_Probability": round(threat_probability * 100, 2),
        "Prediction": prediction
    }])

    # Create data folder if it does not exist
    os.makedirs("data", exist_ok=True)

    # Save record in CSV
    if os.path.exists(file_path):
        new_record.to_csv(
            file_path,
            mode="a",
            header=False,
            index=False
        )
    else:
        new_record.to_csv(file_path, index=False)

    print("📁 Threat History Saved Successfully!")


if __name__ == "__main__":
    save_threat_history(50000, 100000, 0.25, "Normal")
    print("Test record added.")
