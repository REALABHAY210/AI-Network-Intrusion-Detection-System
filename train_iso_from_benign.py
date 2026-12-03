import os, joblib, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest

# 1) LOAD BENIGN CSV
BENIGN_CSV = "data/benign_unsw_sample_5000.csv"
df = pd.read_csv(BENIGN_CSV)

# 2) FEATURES (must match your app)
feature_cols = [
    "IN_BYTES","OUT_BYTES","IN_PKTS","OUT_PKTS","TCP_FLAGS",
    "FLOW_DURATION_MILLISECONDS","SRC_PORT","DST_PORT","PROTO",
    "SRC_TTL","DST_TTL","SLOAD","DLOAD","SPKTS","DPKTS",
    "CT_STATE_TTL","CT_SRV_SRC","CT_SRV_DST","CT_DST_LTM","CT_SRC_LTM",
    "IS_SM_IPS_PORTS"
]

X_benign = df[feature_cols]

# 3) SCALER on benign
scaler = StandardScaler()
X_benign_scaled = scaler.fit_transform(X_benign)

# 4) ISOLATION FOREST on benign
iso = IsolationForest(
    n_estimators=300,
    contamination=0.01,   # lower = less sensitive (try 0.005 if needed)
    random_state=42,
    n_jobs=-1
).fit(X_benign_scaled)

# 5) SAVE
os.makedirs("models", exist_ok=True)
joblib.dump(scaler, "models/standard_scaler.joblib")
joblib.dump(iso,     "models/isolation_forest.joblib")
joblib.dump(feature_cols, "models/feature_names.joblib")
print("✅ Saved: models/standard_scaler.joblib, isolation_forest.joblib, feature_names.joblib")
