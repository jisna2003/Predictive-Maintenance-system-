import sqlite3

conn = sqlite3.connect("database/maintenance.db")
cursor = conn.cursor()

# Add new columns
try:
    cursor.execute("ALTER TABLE predictions ADD COLUMN sensor_result TEXT")
except:
    pass

try:
    cursor.execute("ALTER TABLE predictions ADD COLUMN image_result TEXT")
except:
    pass

try:
    cursor.execute("ALTER TABLE predictions ADD COLUMN log_result TEXT")
except:
    pass

conn.commit()
conn.close()

print("Database updated successfully!")