import sqlite3

conn = sqlite3.connect("database/maintenance.db")
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE predictions ADD COLUMN machine_id TEXT")
    print("Machine ID column added")
except:
    print("Column already exists")

conn.commit()
conn.close()