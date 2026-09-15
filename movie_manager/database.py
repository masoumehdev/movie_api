import sqlite3
import os 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "movie.db")

def create_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS movies(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        year INTEGER,
        rating REAL,
        genre TEXT,
        director TEXT,
        actors TEXT,
        plot TEXT
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS favorites(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_id INTEGER,
        FOREIGN KEY (movie_id) REFERENCES movies(id)
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()