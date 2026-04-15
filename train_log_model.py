# train_log_model.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# CSV format: data/logs/logs_train.csv
# Columns: "text","label"  label = NORMAL / WARNING / FAILURE
df = pd.read_csv("data/logs/logs_train.csv")
X = df["text"]
y = df["label"]

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_vec, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Log model accuracy:", model.score(X_test, y_test))
joblib.dump(model, "models/log_model.pkl")
joblib.dump(vectorizer, "models/log_vectorizer.pkl")