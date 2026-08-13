from flask import Flask, render_template, request, jsonify
import joblib
import os
from indicators import find_indicators

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "stress_model.joblib")
model = joblib.load(MODEL_PATH)


def classify(text: str):
    proba = model.predict_proba([text])[0]
    stress_prob = float(proba[1])  # probability of class 1 = stressed

    if stress_prob >= 0.75:
        level = "High"
    elif stress_prob >= 0.45:
        level = "Moderate"
    else:
        level = "Low"

    return {
        "stress_probability": round(stress_prob * 100, 1),
        "level": level,
        "indicators": find_indicators(text),
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "Please enter some text."}), 400
    if len(text) > 4000:
        text = text[:4000]
    result = classify(text)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
