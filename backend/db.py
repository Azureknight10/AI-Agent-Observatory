import sqlite3
import aiosqlite
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'observatory.db')
SCHEMA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'docs', 'schema.sql')

def init_db():
    """Initialize the database synchronously for setup."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        with open(SCHEMA_PATH, 'r') as f:
            conn.executescript(f.read())
        conn.commit()
    print("Database initialized at", DB_PATH)

async def get_db():
    """Context manager or dependency for aiosqlite connection."""
    db = await aiosqlite.connect(DB_PATH)
    db.row_factory = aiosqlite.Row
    try:
        yield db
    finally:
        await db.close()

if __name__ == "__main__":
    init_db()
