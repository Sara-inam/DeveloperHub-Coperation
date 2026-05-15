# IMPORT LIBRARIES

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

# CREATE FOLDERS

os.makedirs("data", exist_ok=True)
os.makedirs("models", exist_ok=True)
os.makedirs("plots", exist_ok=True)

# DOWNLOAD STOCK DATA

stock_symbol = "AAPL"

data = yf.download(
    stock_symbol,
    start="2020-01-01",
    end="2025-01-01"
)

# Save CSV
data.to_csv("data/stock_data.csv")

print("Stock Data Downloaded Successfully!")

# PREPROCESSING

data['Target_Close'] = data['Close'].shift(-1)

data.dropna(inplace=True)

X = data[['Open', 'High', 'Low', 'Volume']]
y = data['Target_Close']

# TRAIN TEST SPLIT

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    shuffle=False
)

# LINEAR REGRESSION MODEL

lr_model = LinearRegression()

lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)

# RANDOM FOREST MODEL

rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

# SAVE MODELS

joblib.dump(
    lr_model,
    "models/linear_regression.pkl"
)

joblib.dump(
    rf_model,
    "models/random_forest.pkl"
)

print("Models Saved Successfully!")

# PLOT GRAPH

plt.figure(figsize=(14, 7))

plt.plot(
    y_test.values,
    label="Actual Prices",
    linewidth=2
)

plt.plot(
    lr_predictions,
    label="Linear Regression Predictions"
)

plt.plot(
    rf_predictions,
    label="Random Forest Predictions"
)

plt.title("Actual vs Predicted Stock Prices")

plt.xlabel("Days")
plt.ylabel("Closing Price")

plt.legend()

plt.grid(True)

# Save plot
plt.savefig("plots/prediction_plot.png")

plt.show()

# NEXT DAY PREDICTION

latest_data = X.iloc[-1:]

next_day_lr = lr_model.predict(latest_data)

next_day_rf = rf_model.predict(latest_data)

print("\nNext Day Predictions")

print(
    f"Linear Regression: ${next_day_lr[0]:.2f}"
)

print(
    f"Random Forest: ${next_day_rf[0]:.2f}"
)

# MODEL ACCURACY

rmse = np.sqrt(
    mean_squared_error(y_test, rf_predictions)
)

print(f"\nRandom Forest RMSE: {rmse:.2f}")