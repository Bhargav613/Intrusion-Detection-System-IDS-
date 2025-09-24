import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib

# Load your datasets
benign_df = pd.read_parquet("data/benign-monday-no-metadata.parquet")
ddos_df = pd.read_parquet("data/DDoS-Friday-no-metadata.parquet")
portscan_df = pd.read_parquet("data/Portscan-Friday-no-metadata.parquet")

benign_df['label'] = 0
ddos_df['label'] = 1
portscan_df['label'] = 2

df = pd.concat([benign_df, ddos_df, portscan_df], ignore_index=True)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)
df = df.select_dtypes(include=[np.number])

X = df.drop("label", axis=1)
y = df["label"]

# Save feature columns
feature_columns = X.columns
joblib.dump(feature_columns, "models/feature_columns.pkl")

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
joblib.dump(scaler, "models/scaler.pkl")

# Train
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_scaled, y)

# Save trained model
joblib.dump(model, "models/ids_model.pkl")

print("[+] Model, scaler, and feature columns saved successfully!")
