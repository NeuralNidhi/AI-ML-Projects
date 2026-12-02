def detect_threat(bytes_sent, bytes_received):

    if bytes_sent > 100000000:
        print("⚠️ Warning: High Upload Activity!")

    elif bytes_received > 100000000:
        print("⚠️ Warning: High Download Activity!")

    else:
        print("✅ Network Activity Normal")


# Test the function
detect_threat(50000000, 40000000)

detect_threat(150000000, 20000000)

detect_threat(20000000, 150000000)

detect_threat(50000000, 40000000)
