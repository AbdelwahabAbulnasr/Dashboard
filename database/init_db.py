import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'dashboard.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create tables
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monthly_sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            month TEXT NOT NULL,
            category TEXT NOT NULL,
            revenue REAL NOT NULL,
            expenses REAL NOT NULL,
            profit REAL NOT NULL,
            units_sold INTEGER NOT NULL
        )
    """)

    # Check if table already has rows
    cursor.execute("SELECT COUNT(*) FROM monthly_sales")
    if cursor.fetchone()[0] == 0:
        sample_data = [
            ("2026-01", "Hardware", 42000.0, 24000.0, 18000.0, 310),
            ("2026-01", "Software", 68000.0, 19000.0, 49000.0, 540),
            ("2026-01", "Services", 31000.0, 12000.0, 19000.0, 180),
            ("2026-02", "Hardware", 46000.0, 25500.0, 20500.0, 345),
            ("2026-02", "Software", 72000.0, 21000.0, 51000.0, 580),
            ("2026-02", "Services", 34500.0, 13000.0, 21500.0, 195),
            ("2026-03", "Hardware", 51000.0, 27000.0, 24000.0, 390),
            ("2026-03", "Software", 79000.0, 22500.0, 56500.0, 620),
            ("2026-03", "Services", 39000.0, 14500.0, 24500.0, 210),
            ("2026-04", "Hardware", 48000.0, 26000.0, 22000.0, 360),
            ("2026-04", "Software", 84000.0, 23000.0, 61000.0, 660),
            ("2026-04", "Services", 41000.0, 15000.0, 26000.0, 225),
            ("2026-05", "Hardware", 55000.0, 29000.0, 26000.0, 410),
            ("2026-05", "Software", 91000.0, 24500.0, 66500.0, 715),
            ("2026-05", "Services", 45000.0, 16000.0, 29000.0, 240),
            ("2026-06", "Hardware", 59000.0, 31000.0, 28000.0, 440),
            ("2026-06", "Software", 98000.0, 26000.0, 72000.0, 770),
            ("2026-06", "Services", 49000.0, 17500.0, 31500.0, 260),
        ]

        cursor.executemany("""
            INSERT INTO monthly_sales (month, category, revenue, expenses, profit, units_sold)
            VALUES (?, ?, ?, ?, ?, ?)
        """, sample_data)
        conn.commit()
        print(f"Database initialized with {len(sample_data)} records at {DB_PATH}")
    else:
        print(f"Database already populated at {DB_PATH}")

    conn.close()

if __name__ == "__main__":
    init_db()
