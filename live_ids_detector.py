# live_ids_detector.py
import pyshark
import pandas as pd
import joblib
import time
from sklearn.exceptions import NotFittedError

# === CONFIGURATION ===
INTERFACE = r'\Device\NPF_{37F4669B-1F5C-4212-9884-81EAF2E69392}'  # Change to your actual interface ID
MODEL_PATH = "models/ids_model.pkl"
SCALER_PATH = "models/scaler.pkl"
LABELS = ["Benign", "DDoS", "Portscan"]  # Update if more classes

print("[INFO] Loading model and scaler...")
try:
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
except FileNotFoundError:
    print("[ERROR] Model or scaler file not found. Please retrain and export the model.")
    exit()

print(f"[INFO] Starting live capture on {INTERFACE}... Press Ctrl+C to stop.")
capture = pyshark.LiveCapture(interface=INTERFACE)

# === Feature Extraction Function ===
def extract_features(pkt):
    try:
        # Extract packet length
        length = int(pkt.length)

        # Extract protocol as numeric
        proto = pkt.transport_layer
        if proto == 'TCP':
            proto = 0
        elif proto == 'UDP':
            proto = 1
        elif proto == 'ICMP':
            proto = 2
        else:
            proto = 3  # Other

        # Ensure DataFrame column names match training data
        df = pd.DataFrame([[length, proto]], columns=["Length", "Protocol"])
        return df
    except Exception as e:
        return None

# === Live Detection Loop ===
try:
    for pkt in capture.sniff_continuously(packet_count=0):
        features = extract_features(pkt)
        if features is not None:
            try:
                features_scaled = scaler.transform(features)
                prediction = model.predict(features_scaled)[0]
                label = LABELS[prediction]
                print(f"[{time.strftime('%H:%M:%S')}]  [ALERT] {label} traffic detected")
            except NotFittedError:
                print("[ERROR] Scaler or model not properly trained.")
                break
        time.sleep(0.2)

except KeyboardInterrupt:
    print("\n[INFO] Live capture stopped by user.")
