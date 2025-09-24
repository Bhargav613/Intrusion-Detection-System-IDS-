# intrusion_detection_multiclass.py

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

print("Step 1: Loading datasets...")
benign_df = pd.read_parquet("data/benign-monday-no-metadata.parquet")
ddos_df = pd.read_parquet("data/DDoS-Friday-no-metadata.parquet")
portscan_df = pd.read_parquet("data/Portscan-Friday-no-metadata.parquet")
print("Datasets loaded.\n")

print("Step 2: Adding labels...")
benign_df['label'] = 0  # Benign
ddos_df['label'] = 1    # DDoS
portscan_df['label'] = 2  # Portscan
print("Labels added.\n")

print("Step 3: Merging datasets...")
df = pd.concat([benign_df, ddos_df, portscan_df], ignore_index=True)
print(f"Combined dataset shape: {df.shape}\n")

print("Step 4: Shuffling dataset...")
df = df.sample(frac=1, random_state=42).reset_index(drop=True)
print("Data shuffled.\n")

print("Step 5: Cleaning data (selecting numeric columns only)...")
df = df.select_dtypes(include=[np.number])
print(f"Columns after filtering: {df.shape[1]} (including label)\n")

print("Step 6: Splitting features and labels...")
X = df.drop("label", axis=1)
y = df["label"]
print(f"Feature shape: {X.shape}, Label shape: {y.shape}\n")

print("Step 7: Scaling features...")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print("Features scaled.\n")

print("Step 8: Splitting into train and test sets...")
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y)
print(f"Training samples: {X_train.shape[0]}, Testing samples: {X_test.shape[0]}\n")

print("Step 9: Training Random Forest model(this may take several minutes)...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)


import joblib
joblib.dump(model, "ids_model.pkl")  # Save the model
joblib.dump(scaler, "scaler.pkl")    # Save the scaler


print("Model trained.\n")

print("Step 10: Evaluating model...")
y_pred = model.predict(X_test)

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Benign", "DDoS", "Portscan"]))

print("\nConfusion Matrix:")
conf_matrix = confusion_matrix(y_test, y_pred)
sns.heatmap(conf_matrix, annot=True, fmt="d", cmap="Blues",
            xticklabels=["Benign", "DDoS", "Portscan"],
            yticklabels=["Benign", "DDoS", "Portscan"])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")
plt.tight_layout()
plt.show()
