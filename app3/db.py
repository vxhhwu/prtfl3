import sqlite3

DB_NAME = "history.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS calculations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            expression TEXT NOT NULL,
            result TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_calculation(user_id: int, expression: str, result: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO calculations (user_id, expression, result) VALUES (?, ?, ?)",
        (user_id, expression, result)
    )
    conn.commit()
    conn.close()

def get_history(user_id: int, limit: int = 10):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT expression, result, created_at FROM calculations WHERE user_id = ? ORDER BY created_at DESC LIMIT ?",
        (user_id, limit)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows

def clear_history(user_id: int):
    """Удаляет всю историю пользователя."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM calculations WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()