import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent / "monitoring.db"

def create_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            cpu_usage REAL,
            ram_usage REAL,
            disk_usage REAL,
            upload_speed REAL,
            download_speed REAL
        )
    """)

    connection.commit()
    connection.close()

    print("Database and table created successfully!")

if __name__ == "__main__":
    create_database()
