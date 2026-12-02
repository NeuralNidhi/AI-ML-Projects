
import psutil
import csv
import time
import os
from datetime import datetime

os.makedirs("data", exist_ok=True)

file = "data/network_data.csv"

with open(file, "a", newline="") as f:
    writer = csv.writer(f)

    if os.path.getsize(file) == 0:
        writer.writerow([
            "Timestamp",
            "Bytes_Sent",
            "Bytes_Received"
        ])

    print("Data Collection Started")

    try:
        while True:
            network = psutil.net_io_counters()

            writer.writerow([
                datetime.now(),
                network.bytes_sent,
                network.bytes_recv
            ])

            f.flush()

            print("Data Saved Successfully")

            time.sleep(2)

    except KeyboardInterrupt:
        print("Data Collection Stopped")
