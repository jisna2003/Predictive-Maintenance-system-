# predict.py

import joblib
import time
import sqlite3
import json
from utils.image_model import predict_image
from datetime import datetime

from utils.data_loader import *
from utils.preprocessing import *
from utils.explainability import sensor_explain, image_explain, log_explain
from utils.fusion import fuse_results

from image_simulator import simulate_image


# ---------------- DATABASE FUNCTION ----------------

def save_to_database(record):
    conn = sqlite3.connect("database/maintenance.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions (
        machine_id,
        timestamp,
        sensor_file,
        image_file,
        log_text,
        sensor_prediction,
        sensor_confidence,
        image_prediction,
        log_prediction,
        final_prediction,
        severity,
        recommendation,
        explanation
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record["machine_id"],
        record["timestamp"],
        record["sensor_file"],
        record["image_file"],
        record["log_text"],
        record["sensor_prediction"],
        record["sensor_confidence"],
        record["image_prediction"],
        record["log_prediction"],
        record["final_prediction"],
        record["severity"],
        record["recommendation"],
        record["explanation_text"]
    ))

    conn.commit()
    conn.close()


# ---------------- TERMINAL COLORS ----------------

class bcolors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RESET = '\033[0m'


# ---------------- LOAD MODEL ----------------

sensor_model = joblib.load("models/model.pkl")

# ✅ LABEL MAPPING (VERY IMPORTANT)
label_map = {
    0: "NORMAL",
    1: "WARNING",
    2: "FAILURE"
}

print("🚀 Predictive Maintenance System Started...")


last_sensor_file = None


# ---------------- MAIN LOOP ----------------

while True:

    # Simulate image
    simulate_image()

    # Get latest sensor file
    sensor_file = get_latest_sensor_file()

    if sensor_file != last_sensor_file:

        last_sensor_file = sensor_file

        # -------- LOAD DATA --------
        sensor_data = load_latest_sensor()
        image_file = load_latest_image()
        log_text = load_latest_log()

        # -------- SENSOR MODEL --------

        sensor_features = preprocess_sensor(sensor_data)

        # Predict (numeric)
        sensor_pred_num = sensor_model.predict(sensor_features)[0]

        # Convert to label
        sensor_pred = label_map[sensor_pred_num]

        # Confidence
        sensor_prob = sensor_model.predict_proba(sensor_features)[0][sensor_pred_num]

        # Explainability
        sensor_xai = sensor_explain(sensor_model, sensor_features)

        # -------- IMAGE MODEL --------

        image_result = predict_image(image_file)
        image_xai = image_explain(image_result)

        # -------- LOG MODEL --------

        log_result = predict_log(log_text)
        log_xai = log_explain(log_result)

        # -------- FUSION --------

        final_prediction = fuse_results(sensor_pred, image_result, log_result)

        explanation_data = {
            "sensor": sensor_xai,
            "image": image_xai,
            "log": log_xai
        }

        explanation_text = json.dumps(explanation_data, indent=2)

        # -------- SEVERITY --------

        if final_prediction == "FAILURE":
            severity = "CRITICAL"
            recommendation = "Immediate inspection required!"
            color = bcolors.RED

        elif final_prediction == "WARNING":
            severity = "WARNING"
            recommendation = "Monitor machine closely."
            color = bcolors.YELLOW

        else:
            severity = "NORMAL"
            recommendation = "No immediate action required."
            color = bcolors.GREEN

        # -------- PRINT REPORT --------

        print(f"\n{color}===== MACHINE HEALTH REPORT ====={bcolors.RESET}")

        print("Time:", datetime.now().strftime("%H:%M:%S"))

        print("Sensor File:", sensor_file)
        print("Image File:", image_file)

        print("Log File:",
              log_text[:50] + "..." if len(log_text) > 50 else log_text)

        print("\nSensor Prediction:", sensor_pred,
              f"(Confidence: {round(sensor_prob, 2)})")

        print("Image Result:", image_result)
        print("Log Result:", log_result)

        print("Final Prediction:", final_prediction)
        print("Severity Level:", severity)
        print("Recommended Action:", recommendation)

        print("\nExplainable AI:")
        print("Sensor:", sensor_xai)
        print("Image:", image_xai)
        print("Log:", log_xai)

        print(f"{color}----------------------------------{bcolors.RESET}")

        # -------- SAVE TO DATABASE --------

        record = {
            "machine_id": "Machine_A01",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sensor_file": sensor_file,
            "image_file": image_file,
            "log_text": log_text,
            "sensor_prediction": sensor_pred,
            "sensor_confidence": float(sensor_prob),
            "image_prediction": image_result,
            "log_prediction": log_result,
            "final_prediction": final_prediction,
            "severity": severity,
            "recommendation": recommendation,
            "explanation_text": explanation_text
        }

        save_to_database(record)

        print("✅ Prediction saved to database.")

    time.sleep(5)