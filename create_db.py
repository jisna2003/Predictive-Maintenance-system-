import sqlite3
import os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/maintenance.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    sensor_file TEXT,
    image_file TEXT,
    log_text TEXT,
    sensor_prediction TEXT,
    sensor_confidence REAL,
    image_prediction TEXT,
    log_prediction TEXT,
    final_prediction TEXT,
    severity TEXT,
    recommendation TEXT,
    explanation TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")