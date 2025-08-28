import sqlite3

conn = sqlite3.connect("keys.db")
cursor = conn.cursor()

def create_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS file_keys (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        key TEXT
    )
    """)
    conn.commit()

def store_key(filename, key):
    cursor.execute("INSERT INTO file_keys (filename, key) VALUES (?, ?)", (filename, key))
    conn.commit()

def get_key(filename):
    cursor.execute("SELECT key FROM file_keys WHERE filename = ?", (filename,))
    row = cursor.fetchall()
    return row if row else None