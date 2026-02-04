import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "book_your_show.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()

    # Create tables
    with open(os.path.join(os.path.dirname(__file__), "schema.sql")) as f:
        conn.executescript(f.read())

    # ✅ AUTO-SEED CHECK
    cur = conn.execute("SELECT COUNT(*) FROM cities")
    city_count = cur.fetchone()[0]

    if city_count == 0:
        from app.db.seed_data import seed_all
        seed_all(conn)

    conn.commit()
    conn.close()
