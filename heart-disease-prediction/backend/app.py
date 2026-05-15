from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import joblib

app = Flask(__name__)
CORS(app)

model = joblib.load("models/logistic_model.pkl")
scaler = joblib.load("models/scaler.pkl")

@app.route("/")
def home():
    return jsonify({"message": "Heart Disease API Running"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    try:
        input_data = np.array([[
            data["age"],
            data["sex"],
            data["cp"],
            data["trestbps"],
            data["chol"],
            data["fbs"],
            data["restecg"],
            data["thalch"],
            data["exang"],
            data["oldpeak"],
            data["slope"],
            data["ca"],
            data["thal"]
        ]])

        scaled = scaler.transform(input_data)

        pred = model.predict(scaled)[0]
        prob = model.predict_proba(scaled)[0][1]

        return jsonify({
            "prediction": "High Risk" if pred == 1 else "Low Risk",
            "probability": round(prob * 100, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)