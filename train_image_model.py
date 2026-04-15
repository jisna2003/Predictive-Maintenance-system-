# train_image_model.py
import os
import cv2
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

labels_map = {"normal":0, "rust":1, "crack":2}
images = []
labels = []

# Assume images stored as data/images/{normal,rust,crack}/*.jpg
for label in labels_map:
    folder = f"data/images/{label}"
    for img_file in os.listdir(folder):
        img_path = os.path.join(folder, img_file)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue
        img = cv2.resize(img, (100,100))
        images.append(img.flatten())
        labels.append(labels_map[label])

X = np.array(images)
y = np.array(labels)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Image model accuracy:", model.score(X_test, y_test))
joblib.dump(model, "models/image_model.pkl")