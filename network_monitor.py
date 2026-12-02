
import psutil
import time
import joblib
import pandas as pd

from threat_history import save_threat_history

# Load trained ML model
model = joblib.load("model/live_threat_model.pkl")


def monitor_network():

    print("🛡️ AI/ML Network Monitoring Started")

    previous = psutil.net_io_counters()

    try:
        while True:

            time.sleep(2)

            current = psutil.net_io_counters()

            upload = current.bytes_sent - previous.bytes_sent
            download = current.bytes_recv - previous.bytes_recv

            print("Upload Rate:", upload, "Bytes / 2 sec")
            print("Download Rate:", download, "Bytes / 2 sec")

            # Prepare live data
            input_data = pd.DataFrame(
                [[upload, download]],
                columns=["Upload_Rate", "Download_Rate"]
            )

            # ML Prediction
            prediction = model.predict(input_data)[0]
            probability = model.predict_proba(input_data)[0]

            threat_index = list(model.classes_).index(1)
            threat_score = probability[threat_index]

            print(
                "Threat Probability:",
                round(threat_score * 100, 2),
                "%"
            )

            if prediction == 1:
                result = "Threat"
                print("⚠️ ML Alert: Possible Threat Detected!")
            else:
                result = "Normal"
                print("✅ ML Prediction: Network Activity Normal")

            # Save prediction in CSV history
            save_threat_history(
                upload,
                download,
                threat_score,
                result
            )

            print("-------------------------")

            previous = current

    except KeyboardInterrupt:
        print("\nMonitoring Stopped")


if __name__ == "__main__":
    monitor_network()
