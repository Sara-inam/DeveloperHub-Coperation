import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, roc_curve, roc_auc_score
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt
import seaborn as sns



# FOLDERS

os.makedirs("models", exist_ok=True)
os.makedirs("plots", exist_ok=True)


# LOAD DATA
df = pd.read_csv("data/heart.csv")

print("Shape:", df.shape)

# CLEANING
df.drop(columns=["id", "dataset"], inplace=True, errors="ignore")

# sex encoding
df["sex"] = df["sex"].map({"Male": 1, "Female": 0})

# target safety
df["num"] = pd.to_numeric(df["num"], errors="coerce")

# FIX 1: HANDLE CATEGORICAL DATA
categorical_cols = ["cp", "restecg", "slope", "thal"]

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))

# TARGET SPLIT
y = (df["num"] > 0).astype(int)
X = df.drop("num", axis=1)

# FIX 2: HANDLE NaN PROPERLY (IMPORTANT)
imputer = SimpleImputer(strategy="median")
X = pd.DataFrame(imputer.fit_transform(X), columns=X.columns)

# SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# SCALING
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# MODELS
log_model = LogisticRegression(max_iter=1000)
tree_model = DecisionTreeClassifier(max_depth=5)

log_model.fit(X_train_scaled, y_train)
tree_model.fit(X_train_scaled, y_train)

# PREDICTIONS
log_pred = log_model.predict(X_test_scaled)
log_prob = log_model.predict_proba(X_test_scaled)[:, 1]

print("Logistic Accuracy:", accuracy_score(y_test, log_pred))

# CONFUSION MATRIX
cm = confusion_matrix(y_test, log_pred)
plt.figure()
sns.heatmap(cm, annot=True, fmt="d")
plt.title("Confusion Matrix")
plt.savefig("plots/confusion_matrix.png")
plt.close()

# ROC CURVE
fpr, tpr, _ = roc_curve(y_test, log_prob)
auc = roc_auc_score(y_test, log_prob)

plt.figure()
plt.plot(fpr, tpr, label=f"AUC={auc:.2f}")
plt.plot([0,1],[0,1],'--')
plt.legend()
plt.title("ROC Curve")
plt.savefig("plots/roc_curve.png")
plt.close()

# FEATURE IMPORTANCE
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": np.abs(log_model.coef_[0])
}).sort_values(by="Importance", ascending=False)

importance.to_csv("plots/feature_importance.csv", index=False)

plt.figure(figsize=(10,6))
sns.barplot(x="Importance", y="Feature", data=importance)
plt.title("Feature Importance")
plt.savefig("plots/feature_importance.png")
plt.close()

# SAVE MODELS
joblib.dump(log_model, "models/logistic_model.pkl")
joblib.dump(tree_model, "models/decision_tree_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("Training Completed Successfully")