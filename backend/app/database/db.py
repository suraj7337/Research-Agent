import sqlite3

from ..config.settings import settings

DB_NAME = settings.DATABASE_NAME
TABLE_NAME = settings.TABLE_NAME

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        f"""
        CREATE TABLE IF NOT EXISTS {TABLE_NAME}
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT NOT NULL,
            report_path TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()
    conn.close()