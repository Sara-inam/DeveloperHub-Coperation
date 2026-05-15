from flask import Flask, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)

CORS(app)

# Load Model
model = joblib.load(
    "models/random_forest.pkl"
)

# Load Dataset
data = pd.read_csv(
    "data/stock_data.csv"
)

@app.route("/predict", methods=["GET"])

def predict():

    latest = data[
        ['Open', 'High', 'Low', 'Volume']
    ].iloc[-1:]

    prediction = model.predict(latest)

    return jsonify({
        "prediction": round(
            float(prediction[0]), 2
        )
    })

if __name__ == "__main__":
    app.run(debug=True)