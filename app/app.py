
from flask import Flask, request, jsonify, render_template
import numpy as np
import pandas as pd
import joblib
import tensorflow as tf

from pathlib import Path
from urllib.parse import urlparse


app = Flask(__name__)

# --------------------------------------------------
# 1. PROJECT AND MODEL PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

MODEL_PATH = MODEL_DIR / "PhishSentry_Optimized_CNN_BiLSTM.h5"

# --------------------------------------------------
# 2. LOAD OPTIMIZED CNN-BiLSTM MODEL
# --------------------------------------------------

model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False
)

scaler = joblib.load(MODEL_DIR / "scaler.pkl")
selector = joblib.load(MODEL_DIR / "feature_selector.pkl")

# Original 12 features in training order
FEATURE_NAMES = [
    "url_length",
    "hostname_length",
    "path_length",
    "query_length",
    "num_dots",
    "num_hyphens",
    "num_at",
    "num_question",
    "num_equals",
    "num_slashes",
    "num_digits",
    "has_https"
]

# --------------------------------------------------
# 3. URL FEATURE EXTRACTION
# --------------------------------------------------

def extract_url_features(url):

    url = str(url).strip()

    parsed = urlparse(
        url if "://" in url else "https://" + url
    )

    hostname = parsed.hostname or ""
    path = parsed.path or ""
    query = parsed.query or ""

    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "query_length": len(query),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_at": url.count("@"),
        "num_question": url.count("?"),
        "num_equals": url.count("="),
        "num_slashes": url.count("/"),
        "num_digits": sum(c.isdigit() for c in url),
        "has_https": int(url.lower().startswith("https://"))
    }

    return features


# --------------------------------------------------
# 4. MODEL PREDICTION
# --------------------------------------------------

def predict_features(features):

    input_data = pd.DataFrame(
        [[float(features[name]) for name in FEATURE_NAMES]],
        columns=FEATURE_NAMES
    )

    scaled_data = scaler.transform(input_data)

    selected_data = selector.transform(scaled_data)

    model_input = selected_data.astype(np.float32).reshape(
        1, selected_data.shape[1], 1
    )

    probability = float(
        model.predict(model_input, verbose=0)[0][0]
    )

    # Class mapping: 0 = Phishing, 1 = Legitimate
    if probability >= 0.5:
        prediction = "Legitimate"
        confidence = probability
    else:
        prediction = "Phishing"
        confidence = 1 - probability

    return prediction, round(confidence, 4)


# --------------------------------------------------
# 5. URL VALIDATION
# --------------------------------------------------

def validate_url(url):

    if not isinstance(url, str) or not url.strip():
        return False

    url = url.strip()

    if any(char.isspace() for char in url):
        return False

    normalized_url = (
        url if "://" in url else "https://" + url
    )

    try:
        parsed = urlparse(normalized_url)
        hostname = parsed.hostname

        if parsed.scheme not in ("http", "https"):
            return False

        if not hostname or "." not in hostname:
            return False

        return True

    except ValueError:
        return False


# --------------------------------------------------
# 6. WEBSITE HOMEPAGE
# --------------------------------------------------

@app.route("/", methods=["GET"])
def home():

    return render_template("index.html")


# --------------------------------------------------
# 7. URL PREDICTION API
# --------------------------------------------------

@app.route("/predict", methods=["POST"])
def predict_api():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Please provide valid JSON input"
        }), 400

    url = data.get("url", "")

    if not isinstance(url, str) or not url.strip():
        return jsonify({
            "error": "Please enter a valid URL"
        }), 400

    url = url.strip()

    if not validate_url(url):
        return jsonify({
            "error": "Please enter a valid website URL"
        }), 400

    try:
        features = extract_url_features(url)

        prediction, confidence = predict_features(features)

        return jsonify({
            "url": url,
            "prediction": prediction,
            "confidence": confidence
        })

    except Exception:
        app.logger.exception("Prediction failed")

        return jsonify({
            "error": "Prediction could not be completed"
        }), 500


# --------------------------------------------------
# 8. WEBSITE URL SCANNING API
# --------------------------------------------------

@app.route("/scan", methods=["POST"])
def scan():

    return predict_api()


# --------------------------------------------------
# 9. RUN FLASK APPLICATION
# --------------------------------------------------

if __name__ == "__main__":

    print("Optimized CNN-BiLSTM model loaded successfully!")
    print("Flask application started.")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
