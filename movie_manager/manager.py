import sqlite3
from database import DB_PATH

def get_connection():

    return sqlite3.connect(DB_PATH)

def close_connection(conn, cursor):

    if cursor:
        cursor.close()
    if conn:
        conn.close()

def get_title():
    while True:
            title = input("Enter your title:")
    
            if not title:
                print("Title cannot be empty")
                continue
    
            return title

def get_choice(min_choice, max_choice):
    while True:
        try:
            choice = int(input("Enter your selection:"))
        except ValueError:
            print("Enter a valid number")
            continue

        if choice not in range(min_choice, max_choice +1):
            print("Enter a valid number")
            continue

        return choice

def show_movie_info(movie):

    print(f"Title:{movie[1]}")
    print(f"Year:{movie[2]}")
    print(f"Rating:{movie[3]}")
    print(f"Genre:{movie[4]}")
    print(f"Director:{movie[5]}")
    print(f"Actors:{movie[6]}")
    print(f"Plot:{movie[7]}")

def save_movie(data):

    title = data["Title"]
    year = data["Year"]
    genre = data["Genre"]
    director = data["Director"]
    imdbrating = data["imdbRating"]
    actors = data["Actors"]
    plot = data["Plot"]

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()
    
        cursor.execute("SELECT title FROM movies WHERE title = ?",(title,))
        movie = cursor.fetchone()

        if not movie:
            cursor.execute("""
                INSERT INTO movies(title, year, genre, director, rating, actors, plot)
                VALUES(?, ?, ?, ?, ?, ?, ?)
                """,(title, year, genre, director, imdbrating, actors, plot))

            conn.commit()
            print("Movie saved successfully")
            
        else:
            print("movie already exists")
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)

def show_movies():

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM movies")
        movies = cursor.fetchall()

        for movie in movies:
            show_movie_info(movie)
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)

def search_saved_movie():

    title = get_title()

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM movies WHERE title = ?", (title,))

        movie = cursor.fetchone()

        if not movie:
            print("Movie Not found")
            return

        show_movie_info(movie)
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)

def delete_movie():

    title = get_title()

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM movies WHERE title = ?", (title,))

        movie = cursor.fetchone()

        if not movie:
            print("Movie Not found")
            return

        cursor.execute("""
        DELETE FROM movies
        WHERE title = ?
        """, (title,))

        conn.commit()

        print("Movie deleted successfully")
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        
    finally:
        close_connection(conn, cursor)

def edit_movie():

    title = get_title()

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM movies WHERE title = ?", (title,))

        movie = cursor.fetchone()

        if not movie:
            print("Not found movie")
            return
  
        print("""
        1. Edit rating
        2. Edit genre
        3. Edit director
        4. Edit actors
        5. Edit plot
        """)

        columns = {
            1: "rating",
            2: "genre",
            3: "director",
            4: "actors",
            5: "plot"
        }

        choice = get_choice(1, 6)

        column = columns[choice]

        new_value = input("Enter new value:")

        cursor.execute(f"""
        UPDATE movies
        SET {column} = ?
        WHERE title = ?
        """,(new_value, title))

        conn.commit()
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)

    
def sort_movies():

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        print("""
        1. Sort by rating
        2. Sort by title
        3. Sort by year
        """)

        sort_options = {
            1: ("rating", "DESC"),
            2: ("year", "DESC"),
            3: ("title", "ASC")
        }

        choice = get_choice(1, 4)

        column, order = sort_options[choice]

        cursor.execute(f"""
        SELECT * 
        FROM movies
        ORDER BY {column} {order}
        """)

        movies = cursor.fetchall()

        for movie in movies:
            show_movie_info(movie)
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)

def add_to_favorites():

    title = get_title()

    conn = None
    cursor = None

    try:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT id FROM movies WHERE title = ?
        """, (title,))

        movie = cursor.fetchone()

        if not movie:
            print("Not found movie")
            return

        movie_id = movie[0]

        cursor.execute("""
        SELECT * FROM favorites WHERE movie_id = ?
        """, (movie_id,))

        favorite = cursor.fetchone()

        if favorite:
            print("Duplicate data")
            return

        cursor.execute("INSERT INTO favorites(movie_id) VALUES(?)" ,(movie_id,))

        conn.commit()

        print("Movie added to favorites")
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)

def show_favorites():

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT movies.*
        FROM movies
        JOIN favorites
        ON movies.id = favorites.movie_id
        """)

        movies = cursor.fetchall()

        if not movies:
            print("No favorites movie")
            return

        for movie in movies:
            show_movie_info(movie)
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)

def remove_from_favorites():

    title = get_title()

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM movies WHERE title = ?",(title,))

        movie = cursor.fetchone()

        if not movie:
            print("Not found movie")
            return

        movie_id = movie[0]

        cursor.execute("SELECT * FROM favorites WHERE movie_id = ?",(movie_id,))

        favorite = cursor.fetchone()

        if not favorite:
            print("Movie is not in favorites")
            return

        cursor.execute("DELETE FROM favorites WHERE movie_id = ?",(movie_id,))

        conn.commit()

        print("Movie removed from  favorites")
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        close_connection(conn, cursor)
