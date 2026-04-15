import sqlite3

conn = sqlite3.connect("database/maintenance.db")
cursor = conn.cursor()

cursor.execute("""
SELECT id, timestamp, sensor_file, final_prediction, severity
FROM predictions
ORDER BY id DESC
LIMIT 10
""")

rows = cursor.fetchall()

print("\nLatest Predictions:\n")

for r in rows:
    print(f"ID: {r[0]}")
    print(f"Time: {r[1]}")
    print(f"Sensor File: {r[2]}")
    print(f"Prediction: {r[3]}")
    print(f"Severity: {r[4]}")
    print("-----------------------------")

conn.close()