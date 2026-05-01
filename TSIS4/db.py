import psycopg2
from config import DB_CONFIG

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(100) UNIQUE NOT NULL,
            score INTEGER DEFAULT 0,
            level INTEGER DEFAULT 1
        )
    """)

    conn.commit()
    cur.close()
    conn.close()

def get_or_create_user(username):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT score, level FROM users WHERE username = %s", (username,))
    user = cur.fetchone()

    if user is None:
        cur.execute(
            "INSERT INTO users(username) VALUES (%s) RETURNING score, level",
            (username,)
        )
        user = cur.fetchone()
        conn.commit()

    cur.close()
    conn.close()
    return user

def save_user(username, score, level):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET score = %s, level = %s WHERE username = %s",
        (score, level, username)
    )

    conn.commit()
    cur.close()
    conn.close()