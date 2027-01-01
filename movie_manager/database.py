import sqlite3
import os 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "movies.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def create_database():

    conn = get_connection()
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
        plot TEXT,
        poster TEXT
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS favorites(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_id INTEGER UNIQUE,
        FOREIGN KEY (movie_id) REFERENCES movies(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()

# if __name__ == "__main__":
#     create_database()
#     print("New database created successfully!")

def migrate_favorites_table():

    conn = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("BEGIN")

        cursor.execute("""
        CREATE TABLE favorites_new(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_id INTEGER UNIQUE,
            FOREIGN KEY (movie_id)
            REFERENCES movies(id) ON DELETE CASCADE
        )
        """)

        cursor.execute("""
        INSERT INTO favorites_new(id, movie_id)
        SELECT id, movie_id FROM favorites
        """)

        cursor.execute("DROP TABLE favorites")

        cursor.execute("""
        ALTER TABLE favorites_new RENAME TO favorites
        """)

        conn.commit()
        print("Favorites table migrated successfully!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Migration error: {e}")

    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    create_database()
    print("Database is ready!")