import pandas as pd
import numpy as np
import os
import joblib
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# ------------------------------------

data_file_path = r"... your path ..."

df = pd.read_csv(data_file_path, low_memory=False, on_bad_lines='skip')
df.columns = df.columns.str.strip()
df.fillna(0, inplace=True)
df.replace([np.inf, -np.inf], 0, inplace=True)

df["Attack"] = df["Attack"].astype(str).str.strip().str.lower()

# -------------------------------------------------------

X = df.drop(['Label', 'Attack'], axis=1, errors='ignore')
X = X.select_dtypes(include=[np.number])

feature_names = X.columns.tolist()

# ----------------------------------------------------------

benign_df = df[df["Attack"] == "benign"]
X_benign = benign_df[feature_names]

scaler = StandardScaler()
X_benign_scaled = scaler.fit_transform(X_benign)

# ------------------------------------------------------------------

iso_model = IsolationForest(
    n_estimators=300,
    contamination=0.01,   
    random_state=42,
    n_jobs=-1
)
iso_model.fit(X_benign_scaled)

print("Isolation Forest trained correctly.")

# ------------------------------------------------------------
X_scaled_all = scaler.transform(X)

attack_df = df[df["Attack"] != "benign"]
X_attack = X_scaled_all[df["Attack"] != "benign"]
y_attack = attack_df["Attack"]

X_train, X_test, y_train, y_test = train_test_split(
    X_attack, y_attack, test_size=0.2, random_state=42, stratify=y_attack
)

rf_model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

rf_model.fit(X_train, y_train)

print("Random Forest trained.")
print(classification_report(y_test, rf_model.predict(X_test)))

#-------------------------------------------------------------------
os.makedirs("models", exist_ok=True)

joblib.dump(iso_model, "models/isolation_forest.joblib")
joblib.dump(rf_model, "models/random_forest_classifier.joblib")
joblib.dump(scaler, "models/standard_scaler.joblib")
joblib.dump(feature_names, "models/feature_names.joblib")

print("✅ Models saved successfully.")
