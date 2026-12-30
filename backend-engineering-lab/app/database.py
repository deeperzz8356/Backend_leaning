import sqlite3
from app.schemas import models
DB_PATH="lab.db"
def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    connection=get_connection()
    cursor=connection.cursor()
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS models (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                provider TEXT NOT NULL,
                available INTEGER NOT NULL CHECK (available IN (0, 1))
            )
            """
        )
        connection.execute(
            """CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                pass_hash TEXT NOT NULL
                )"""
            
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS sessions(
                session_id  TEXT PRIMARY KEY,
                user_id INTEGER  NOT NULL,
                expries_at INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
                
            )
            """
        )
        # cursor.executemany("""
        #     INSERT INTO models (id, name, provider, available)
        #     VALUES (:id, :name, :provider, :available)
        #     """, models)
        connection.commit()
    finally:
        connection.close()