# live_detection.py
import pandas as pd
import joblib
import time
import ipaddress
from sklearn.preprocessing import StandardScaler

MODEL_FILE = "models/ids_model.pkl"
SCALER_FILE = "models/scaler.pkl"
FEATURE_FILE = "models/feature_names.pkl"
CSV_FILE = "live_flows.csv"

print("[INFO] Loading model and scaler...")
model = joblib.load(MODEL_FILE)
scaler = joblib.load(SCALER_FILE)
feature_names = joblib.load(FEATURE_FILE)

print("[INFO] Starting live detection...")
while True:
    try:
        df = pd.read_csv(CSV_FILE, sep="\\", engine="python", encoding="utf-16")



        # Convert IPs to integers
        df["ip.src"] = df["ip.src"].apply(lambda x: int(ipaddress.ip_address(x)))
        df["ip.dst"] = df["ip.dst"].apply(lambda x: int(ipaddress.ip_address(x)))

        # Align features
        for col in feature_names:
            if col not in df.columns:
                df[col] = 0
        df = df[feature_names]

        X_scaled = scaler.transform(df)
        predictions = model.predict(X_scaled)

        for p in predictions:
            print(f"[ALERT] Detected: {p}")

        time.sleep(2)
    except KeyboardInterrupt:
        print("[INFO] Stopping live detection.")
        break
    except Exception as e:
        print("[ERROR]", e)
        time.sleep(2)
