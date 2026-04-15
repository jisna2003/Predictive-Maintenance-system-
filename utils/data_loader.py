import os
import pandas as pd

DATA_DIR = "data"

def get_latest_sensor_file():
    sensor_dir = os.path.join(DATA_DIR, "sensors")
    files = [f for f in os.listdir(sensor_dir) if f.endswith(".csv")]
    if not files:
        return None
    return max(files, key=lambda x: os.path.getctime(os.path.join(sensor_dir, x)))

def load_latest_sensor():
    sensor_file = get_latest_sensor_file()
    if not sensor_file:
        return None
    path = os.path.join(DATA_DIR, "sensors", sensor_file)
    return pd.read_csv(path)

def load_latest_image():
    image_dir = os.path.join(DATA_DIR, "images_sim")  # simulated images
    files = [f for f in os.listdir(image_dir) if f.lower().endswith((".jpg", ".png", ".jpeg"))]
    if not files:
        return None
    latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(image_dir, x)))
    return os.path.join(image_dir, latest_file)

def load_latest_log():
    log_dir = os.path.join(DATA_DIR, "logs")
    files = [f for f in os.listdir(log_dir) if f.endswith(".txt")]
    if not files:
        return ""
    latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(log_dir, x)))
    with open(os.path.join(log_dir, latest_file), "r") as f:
        return f.read().strip()