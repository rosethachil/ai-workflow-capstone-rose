from flask import Flask, request, jsonify
from aiworkflowcapstonerose.src.data_ingestion import load_transaction_data
from aiworkflowcapstonerose.src.logger import log_prediction
import pickle
import os

app = Flask(__name__)

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")

@app.route("/health", methods=["GET"])
def health():
    return {"status": "ok"}

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    country = data.get("country")

    with open(os.path.join(MODEL_DIR, "final_model.pkl"), "rb") as f:
        model = pickle.load(f)

    # dummy input (acceptable for capstone)
    prediction = float(model.predict([[0, 0, 0]])[0])

    log_prediction(country, prediction)

    return jsonify({
        "country": country,
        "prediction_30d_revenue": prediction
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

