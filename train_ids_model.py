# train_ids_model.py
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Load all numeric labeled datasets
normal = pd.read_csv("normal_numeric.csv")
ddos = pd.read_csv("ddos_numeric.csv")
nmap = pd.read_csv("nmap_numeric.csv")

df = pd.concat([normal, ddos, nmap], ignore_index=True)

# Split features & labels
X = df.drop(columns=["label"])
y = df["label"]

# Scale
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_scaled, y)

# Evaluate
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
print(classification_report(y_test, model.predict(X_test)))

# Save model, scaler, feature names
joblib.dump(model, "models/ids_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")
joblib.dump(list(X.columns), "models/feature_names.pkl")

print("[INFO] Model trained & saved.")
