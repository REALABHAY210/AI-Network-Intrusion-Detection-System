import os
import time
from collections import Counter

import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

# Gemini
import google.generativeai as genai

# -----------------------------------------------------------------------------
# CONFIG
# -----------------------------------------------------------------------------

YOUR_API_KEY = "AIzaSyBaZblRGyJ5qOg2D7IHReX4GBCyZqYK4s0"

UPLOAD_FOLDER = "uploads"
ALLOWED_EXT = {"csv"}

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

if YOUR_API_KEY:
    try:
        genai.configure(api_key=YOUR_API_KEY)
        print("Gemini configured.")
    except Exception as e:
        print("Warning: Gemini configuration failed:", e)
else:
    print("Gemini API key missing. Set GENIE_API_KEY to use AI report.")

# -----------------------------------------------------------------------------
# LOAD MODELS
# -----------------------------------------------------------------------------

try:
    iso_model = joblib.load("models/isolation_forest.joblib")
    rf_model = joblib.load("models/random_forest_classifier.joblib")
    scaler = joblib.load("models/standard_scaler.joblib")
    feature_names = joblib.load("models/feature_names.joblib")

    print("Models loaded successfully.")
except Exception as e:
    print("ERROR LOADING MODELS:", e)
    iso_model = None

# -----------------------------------------------------------------------------
# HELPERS
# -----------------------------------------------------------------------------

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXT

def safe_read_csv(path):
    try:
        return pd.read_csv(path, low_memory=False, on_bad_lines="skip")
    except Exception as e:
        raise RuntimeError(f"Failed to read CSV: {e}")

def align_and_fill(df, columns):
    df_local = df.copy()
    missing = [c for c in columns if c not in df_local.columns]

    for c in missing:
        df_local[c] = 0  # add missing numeric columns

    return df_local[columns]

def get_gemini_analysis(attack_name, top_features_dict):
    if not YOUR_API_KEY:
        return "Gemini AI key missing. Set GENIE_API_KEY to enable AI analysis."

    traffic_summary = ", ".join(
        f"{k}: {float(v):.2f}" for k, v in top_features_dict.items()
    )

    prompt = f"""
My network intrusion detection system detected an attack.

Attack Type: {attack_name}

Key Traffic Data: {traffic_summary}

Provide a simple, clear report:

1. What is this attack?
2. What is the impact?
3. What should I do now?

Do NOT use complex cybersecurity jargon.
"""

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        resp = model.generate_content(prompt)

        return resp.text
    except Exception as e:
        return f"Gemini Error: {e}"

# -----------------------------------------------------------------------------
# ROUTES
# -----------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("upload.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    if iso_model is None:
        return "Models not loaded. Fix your 'models/' folder.", 500

    if "file" not in request.files:
        return redirect(url_for("index"))

    file = request.files["file"]
    if file.filename == "":
        return redirect(url_for("index"))

    if not allowed_file(file.filename):
        return "Upload only CSV files.", 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    # -------------------------------------------------------------------------
    # READ CSV
    # -------------------------------------------------------------------------
    try:
        df = safe_read_csv(filepath)
    except Exception as e:
        return f"Failed to read CSV: {e}", 400

    df.columns = df.columns.str.strip()
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.fillna(0, inplace=True)

    start_time = time.time()

    # -------------------------------------------------------------------------
    # PREPROCESS
    # -------------------------------------------------------------------------
    try:
        X_iso = align_and_fill(df, feature_names)
        X_iso_scaled = scaler.transform(X_iso)
    except Exception as e:
        return f"Column mismatch: {e}. CSV must match training columns.", 500

    # -------------------------------------------------------------------------
    # ISOLATION FOREST (1 = normal, -1 = anomaly)
    # -------------------------------------------------------------------------
    iso_preds = iso_model.predict(X_iso_scaled)
    print("iso preds head:", iso_preds[:10])
    print("decision head:", iso_model.decision_function(X_iso_scaled[:10]))

    anomalies_mask = (iso_preds == -1)
    df["Anomaly"] = anomalies_mask.astype(int)

    anomalies_df = df[df["Anomaly"] == 1].copy()

    attack_counts = {}
    gemini_report = "No anomalies detected."

    # -------------------------------------------------------------------------
    # ATTACK CLASSIFICATION
    # -------------------------------------------------------------------------
    if not anomalies_df.empty:
        X_clf = align_and_fill(anomalies_df, feature_names)
        X_clf_scaled = scaler.transform(X_clf)

        try:
            attack_preds = rf_model.predict(X_clf_scaled)
            df.loc[anomalies_df.index, "Attack_Type"] = attack_preds
        except Exception:
            df.loc[anomalies_df.index, "Attack_Type"] = "unknown"

        attack_counts = dict(Counter(df.loc[anomalies_df.index]["Attack_Type"]))

        # Gemini Top Feature preparation
        first_idx = anomalies_df.index[0]
        row = X_iso.loc[first_idx]
        topk = row.abs().nlargest(5).to_dict()
        first_attack = df.loc[first_idx, "Attack_Type"]

        gemini_report = get_gemini_analysis(first_attack, topk)

    # -------------------------------------------------------------------------
    # RENDER RESULTS
    # -------------------------------------------------------------------------
    processing_ms = round((time.time() - start_time) * 1000, 2)

    display_df = anomalies_df
    if len(display_df) > 500:
        display_df = display_df.head(500)

    table_html = display_df.to_html(
        classes="table table-striped table-hover",
        index=False
    )

    chart_labels = list(attack_counts.keys())
    chart_values = [int(v) for v in attack_counts.values()]

    return render_template(
        "results.html",
        total_rows=len(df),
        anomalies_count=len(anomalies_df),
        processing_ms=processing_ms,
        gemini_report=gemini_report,
        table_html=table_html,
        chart_labels=chart_labels,
        chart_values=chart_values
    )

# -----------------------------------------------------------------------------
# GEMINI SEARCH ROUTE (for smart search in dashboard)
# -----------------------------------------------------------------------------

from flask import jsonify

@app.route("/ask_gemini", methods=["POST"])
def ask_gemini():
    """
    Handles Gemini smart queries from the dashboard search bar.
    Example: ask things like 'Explain anomalies', 'Summarize attack types', etc.
    """
    try:
        data = request.get_json()
        user_query = data.get("query", "")
        context = data.get("context", "")

        if not user_query.strip():
            return jsonify({"error": "Empty query"}), 400

        model = genai.GenerativeModel("gemini-2.0-flash")
        prompt = f"""
        Network intrusion analysis dashboard:
        {context}

        The user asked: "{user_query}"

        Please provide a clear, professional, concise AI-generated answer.
        """
        response = model.generate_content(prompt)

        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)