from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO
import sqlite3
import time
import threading
import json
from datetime import datetime

app = Flask(__name__)
socketio = SocketIO(app)

DB_PATH = "database/maintenance.db"


def get_db():
    return sqlite3.connect(DB_PATH)


# ---------------- DASHBOARD ----------------
@app.route("/")
def dashboard():
    return render_template("dashboard.html")


# ---------------- HISTORY ----------------
@app.route("/history")
def history():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT machine_id, timestamp, final_prediction, severity,
           recommendation, sensor_prediction, image_prediction,
           log_prediction, explanation
    FROM predictions
    ORDER BY id DESC
    LIMIT 50
    """)

    rows = cursor.fetchall()
    conn.close()

    data = []

    for r in rows:

        explanation = json.loads(r[8]) if r[8] else {}

        data.append({
            "machine": r[0],
            "time": r[1],
            "prediction": r[2],
            "severity": r[3],
            "recommendation": r[4],
            "sensor": r[5],
            "image": r[6],
            "log": r[7],
            "explain": explanation
        })

    return jsonify(data)


# ---------------- SEARCH ----------------
@app.route("/search")
def search():

    date = request.args.get("date")
    time_val = request.args.get("time")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT machine_id, timestamp, final_prediction, severity,
           recommendation
    FROM predictions
    WHERE timestamp LIKE ?
    ORDER BY id DESC
    """, (f"{date} {time_val}%",))

    rows = cursor.fetchall()
    conn.close()

    return jsonify(rows)


# =========================================================
# 🔥 NEW FEATURE: MANUAL SENSOR PREDICTION API
# =========================================================
@app.route("/manual_predict", methods=["POST"])
def manual_predict():

    data = request.json

    tool_wear = float(data.get("tool_wear", 0))
    torque = float(data.get("torque", 0))
    rotational_speed = float(data.get("rpm", 0))
    temperature = float(data.get("air_temp", 0))   

    # ---------------- RULE-BASED MODEL ----------------
    prediction = "NORMAL"
    severity = "LOW"
    recommendation = "Machine working fine"

    if tool_wear > 100 and torque > 50:
        prediction = "FAILURE"
        severity = "HIGH"
        recommendation = "Stop machine immediately"

    elif rotational_speed > 1600:
        prediction = "WARNING"
        severity = "MEDIUM"
        recommendation = "Check machine condition"

    elif 20 <= temperature <= 80:
        prediction = "NORMAL"
        severity = "LOW"
        recommendation = "Temperature stable"

    # ---------------- EXPLAINABLE AI ----------------
    sensor_explain = {
        "tool_wear": f"{tool_wear} (High wear)" if tool_wear > 100 else f"{tool_wear} (Normal)",
        "torque": f"{torque} (High load)" if torque > 50 else f"{torque} (Normal)",
        "rotational_speed": f"{rotational_speed} (High speed)" if rotational_speed > 1600 else f"{rotational_speed} (Normal)",
        "temperature": f"{temperature} (Safe)" if 20 <= temperature <= 80 else f"{temperature} (Out of range)"
    }

    explanation = {
        "sensor": sensor_explain,
        "image": "Manual input mode (no image analysis)",
        "log": "Manual input mode (no log analysis)"
    }

    # ---------------- SAVE TO DATABASE ----------------
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions (
        machine_id, timestamp, final_prediction, severity,
        recommendation, sensor_prediction, image_prediction,
        log_prediction, explanation
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        "MANUAL_INPUT",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        prediction,
        severity,
        recommendation,
        prediction,
        "N/A",
        "N/A",
        json.dumps(explanation)
    ))

    conn.commit()
    conn.close()

    # ---------------- SEND TO FRONTEND ----------------
    response = {
        "machine_id": "MANUAL",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "prediction": prediction,
        "severity": severity,
        "recommendation": recommendation,
        "sensor": sensor_explain,
        "image": explanation["image"],
        "log": explanation["log"]
    }

    socketio.emit("new_prediction", response)

    return jsonify(response)


# ---------------- REALTIME UPDATE ----------------
def background_thread():

    last_id = None

    while True:

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT id,machine_id,timestamp,final_prediction,severity,
               recommendation,sensor_prediction,image_prediction,
               log_prediction,explanation
        FROM predictions
        ORDER BY id DESC LIMIT 1
        """)

        row = cursor.fetchone()
        conn.close()

        if row and row[0] != last_id:

            last_id = row[0]

            explanation = json.loads(row[9]) if row[9] else {}

            data = {
                "machine_id": row[1],
                "time": row[2],
                "prediction": row[3],
                "severity": row[4],
                "recommendation": row[5],
                "sensor": explanation.get("sensor", {}),
                "image": explanation.get("image", ""),
                "log": explanation.get("log", "")
            }

            socketio.emit("new_prediction", data)

        time.sleep(2)


# start background thread
thread = threading.Thread(target=background_thread)
thread.daemon = True
thread.start()


if __name__ == "__main__":
    socketio.run(app, debug=True)