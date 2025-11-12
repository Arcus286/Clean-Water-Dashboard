from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)  # Allow frontend connection (React → Flask)

# Load models
rf = joblib.load("random_forest_model.pkl")
xgb = joblib.load("xgboost_model.pkl")
meta = joblib.load("meta_model.pkl")

@app.route("/")
def home():
    return jsonify({"message": "Water Potability API is running ✅"})

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json
        features = np.array(list(data.values())).reshape(1, -1)

        rf_prob = rf.predict_proba(features)[0][1]
        xgb_prob = xgb.predict_proba(features)[0][1]

        meta_input = np.array([[rf_prob, xgb_prob]])
        final_pred = meta.predict(meta_input)[0]
        final_conf = meta.predict_proba(meta_input)[0][int(final_pred)] * 100

        # Decision logic
        if final_conf < 60:
            verdict = "Needs Lab Testing 🧪"
            color = "orange"
        else:
            verdict = "Safe ✅" if final_pred == 1 else "Unsafe ⚠️"
            color = "green" if final_pred == 1 else "red"

        return jsonify({
    "verdict": verdict,
    "color": color,
    "confidence": round(float(final_conf), 2),
    "rf_prob": round(float(rf_prob) * 100, 2),
    "xgb_prob": round(float(xgb_prob) * 100, 2)
})


    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True, port=5000)


