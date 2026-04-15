import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# ============================
# Paths
# ============================

DATA_PATH = "data/training/nasa_data.csv"
MODEL_PATH = "models/model.pkl"


# ============================
# Load Dataset
# ============================

print("Loading dataset...")

df = pd.read_csv(DATA_PATH)

print("Dataset Loaded!")
print("Shape:", df.shape)


# ============================
# Select Features (ONLY Sensors)
# ============================

features = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

target = "Machine failure"


X = df[features]
y = df[target]


# ============================
# Train-Test Split
# ============================

print("Splitting data...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# ============================
# Train Model
# ============================

print("Training model...")

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)


# ============================
# Evaluate
# ============================

print("Evaluating model...")

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", round(accuracy, 4))


# ============================
# Save Model
# ============================

print("Saving model...")

os.makedirs("models", exist_ok=True)

joblib.dump(model, MODEL_PATH)

print("Model saved at:", MODEL_PATH)


# ============================
# Done
# ============================

print("Training Completed Successfully!")