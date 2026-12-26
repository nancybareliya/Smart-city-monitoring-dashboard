import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "citywatch.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                location TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            INSERT OR IGNORE INTO cities (name, latitude, longitude)
            VALUES ('Gwalior', 26.2183, 78.1828)
        """)
        conn.executemany("""
            INSERT OR IGNORE INTO cities (name, latitude, longitude)
            VALUES (?, ?, ?)
        """, [
            ("Bhopal", 23.2599, 77.4126),
            ("Indore", 22.7196, 75.8577),
            ("Ujjain", 23.1765, 75.7885),
            ("Delhi", 28.6139, 77.2090)
        ])


        conn.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                report_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                message TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'New',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                acknowledged_at TEXT,
                resolved_at TEXT
            )
        """)


# Add city column to existing reports table if needed
        columns = [
            row["name"]
            for row in conn.execute(
                "PRAGMA table_info(reports)"
            ).fetchall()
        ]

        if "city" not in columns:
            conn.execute("""
                ALTER TABLE reports
                ADD COLUMN city TEXT NOT NULL DEFAULT 'Gwalior'
            """)
        # Store previously fetched weather data
        conn.execute("""
            CREATE TABLE IF NOT EXISTS weather_cache (
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                weather_data TEXT NOT NULL,
                saved_at REAL NOT NULL,
                PRIMARY KEY (latitude, longitude)
            )
        """)







