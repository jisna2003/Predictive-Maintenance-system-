# utils/preprocessing.py
import cv2
import numpy as np
import pandas as pd
import joblib

# Load trained image & log models
image_model = joblib.load("models/image_model.pkl")
log_model = joblib.load("models/log_model.pkl")
log_vectorizer = joblib.load("models/log_vectorizer.pkl")

# Sensor preprocessing
def preprocess_sensor(df):
    return df  # keep DataFrame for sklearn

# Image preprocessing
def preprocess_image(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Image not found: {image_path}")
    img = cv2.resize(img, (100,100))
    features = img.flatten()/255.0
    return features.reshape(1,-1)

# Image prediction
def predict_image(image_path):
    features = preprocess_image(image_path)
    pred = image_model.predict(features)[0]
    labels_map = {0:"normal",1:"rust",2:"crack"}
    return labels_map[pred]

# Log prediction
def predict_log(log_text):
    X_vec = log_vectorizer.transform([log_text])
    pred = log_model.predict(X_vec)[0]
    return pred