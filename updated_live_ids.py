import time
import pandas as pd
import joblib
import os

# Load trained model, scaler, and feature column list
model = joblib.load("models/ids_model.pkl")
scaler = joblib.load("models/scaler.pkl")
feature_columns = joblib.load("feature_columns.pkl")  # saved during training

live_csv = "live_flows.csv"
processed_count = 0

print("[*] Starting continuous IDS detection...")
print("[*] Make sure CICFlowMeter is capturing to:", live_csv)
print("[*] Press Ctrl+C to stop.")

while True:
    try:
        if os.path.exists(live_csv):
            df = pd.read_csv(live_csv)

            # Ensure enough new rows
            if len(df) > processed_count:
                new_data = df.iloc[processed_count:]  # process only new rows

                # Keep only the columns the model expects
                new_data = new_data[feature_columns]

                # Handle missing values
                new_data = new_data.fillna(0)

                # Scale features
                new_scaled = scaler.transform(new_data)

                # Predict
                predictions = model.predict(new_scaled)

                for i, pred in enumerate(predictions):
                    label = "Benign" if pred == 0 else ("DDoS" if pred == 1 else "Portscan")
                    print(f"[+] Packet {processed_count + i + 1}: Detected → {label}")

                processed_count = len(df)
        else:
            print("[!] Waiting for live_flows.csv to appear...")
        
        time.sleep(2)  # wait 2 seconds, then check again

    except KeyboardInterrupt:
        print("\n[!] Stopping IDS detection.")
        break
    except Exception as e:
        print("[Error]", e)
        time.sleep(2)
