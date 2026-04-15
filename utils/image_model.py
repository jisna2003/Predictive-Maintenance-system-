# utils/image_model.py

import joblib
import cv2
import numpy as np

# Load trained model
model = joblib.load("models/image_model.pkl")

# Label mapping (same as training)
label_map = {
    0: "NORMAL",
    1: "WARNING",   # rust
    2: "FAILURE"    # crack
}


# -------- PREPROCESS --------
def preprocess_image(img_path):

    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

    if img is None:
        return None

    img = cv2.resize(img, (100, 100))
    img = img.flatten()
    img = np.array(img).reshape(1, -1)

    return img


# -------- PREDICT --------
def predict_image(image_file):

    if image_file is None:
        return "NORMAL"

    features = preprocess_image(image_file)

    if features is None:
        return "NORMAL"

    # Prediction
    pred = model.predict(features)[0]

    # Probabilities (IMPORTANT)
    probs = model.predict_proba(features)[0]

    confidence = float(np.max(probs))

    # Map label
    result = label_map[pred]

    print(f"📸 Image Prediction: {result} (Confidence: {round(confidence,2)})")

    # 🔥 IMPORTANT FIX (BALANCING LOGIC)

    # If confidence is low → treat as NORMAL
    if confidence < 0.6:
        return "NORMAL"

    # If rust but not strong confidence → downgrade to NORMAL
    if result == "WARNING" and confidence < 0.7:
        return "NORMAL"

    return result