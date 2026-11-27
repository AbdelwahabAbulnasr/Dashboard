import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'dashboard.db')

def get_db_connection():
    """Returns a SQLite connection configured to return dict-like rows."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
