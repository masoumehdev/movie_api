from flask import Flask, request, render_template, redirect, url_for, flash
import sqlite3
from pathlib import Path
import math
import os
import logging
from dotenv import load_dotenv
import sys

logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent

ENV_PATH = BASE_DIR.parent / "movie_manager" / ".env"
load_dotenv(ENV_PATH)

sys.path.append(str(BASE_DIR.parent / "movie_manager"))

from api import search_movie
from manager import save_movie, add_to_favorites, show_favorites, remove_from_favorites

API_KEY = os.getenv("API_KEY")

def check_api_key():
    key = request.headers.get("X-API-Key")

    if not key:
        return{"error": "API key is required"}, 401

    if key != API_KEY:
        return{"error": "Invalid API key"}, 401

    return None

load_dotenv(ENV_PATH)

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

print("Secret key loaded:", bool(app.secret_key))
print("ENV path exists:", ENV_PATH.exists())

DB_PATH = BASE_DIR.parent / "movie_manager" / "movies.db" 

def get_connection():
    return sqlite3.connect(DB_PATH)

def validate_movie_data(data):
    if not data:
        return {"error": "JSON is required"}, 400
    
    if "title" not in data:
        return {"error": "Title is required"}, 400
    
    if not isinstance(data["title"], str):
        return {"error": "Title must be a string"}, 400
    
    if not data["title"].strip():
        return {"error": "Title is required"}, 400
    
    if "year" not in data:
        return {"error": "Year is required"}, 400
    
    if isinstance(data["year"], bool) or not isinstance(data["year"], int):
        return {"error": "Year must be an integer"}, 400
    
    if data["year"] < 1800 or data["year"] > 2026:
        return {"error": "Invalid year"}, 400
    
    if "rating" in data:
        if data["rating"] is not None:
            if isinstance(data["rating"], bool) or not isinstance(data["rating"], (int, float)):
                return {"error": "Rating must be a number"}, 400
    
            if data["rating"] < 0 or data["rating"] > 10:
                return {"error": "Rating must be between 0 and 10"}, 400
    
    for field in ["genre", "director", "actors", "plot"]:
        if field in data and data[field] is not None:
            if not isinstance(data[field], str):
                return {"error": f"{field} must be a string"}, 400
            
    return None

@app.route("/search-movie")
def search_external_movie():

    title = request.args.get("title", "").strip()

    conn = None
    cursor = None

    try:
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Check if movie exists in database
        cursor.execute("""
            SELECT
                movies.id,
                movies.title,
                movies.year,
                movies.rating,
                movies.genre,
                movies.director,
                movies.poster,
                movies.plot,
                movies.actors,
                CASE
                    WHEN favorites.movie_id IS NOT NULL THEN 1
                    ELSE 0
                END AS is_favorite
            FROM movies
            LEFT JOIN favorites
            ON movies.id = favorites.movie_id
            WHERE movies.title LIKE ?
            ORDER BY movies.id DESC
        """, (f"%{title}%",))

        search_results = cursor.fetchall()

        # Get all saved movies
        cursor.execute("""
            SELECT
                movies.id,
                movies.title,
                movies.year,
                movies.rating,
                movies.genre,
                movies.director,
                movies.poster,
                movies.plot,
                movies.actors,
                CASE
                    WHEN favorites.movie_id IS NOT NULL THEN 1
                    ELSE 0
                END AS is_favorite
            FROM movies
            LEFT JOIN favorites
            ON movies.id = favorites.movie_id
            ORDER BY movies.id DESC
        """)

        movies = cursor.fetchall()

        cursor.execute("SELECT COUNT(*) FROM favorites")
        favorites_count = cursor.fetchone()[0]

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()

    if not title:
        return render_template(
            "index.html",
            movies=movies,
            search="",
            external_movie=None,
            error="Please enter a movie title",
            favorites_count=favorites_count
        )

    if search_results:
        return render_template(
            "index.html",
            movies=movies,
            search_results=search_results,
            search=title,
            external_movie=None,
            favorites_count=favorites_count
        )

    movie = search_movie(title)

    if not movie:
        return render_template(
            "index.html",
            movies=movies,
            search="",
            search_results=[],
            external_movie=None,
            error="Movie not found or service unavailable",
            favorites_count=favorites_count
        )

    return render_template(
        "index.html",
        movies=movies,
        search="",
        search_results=[],
        external_movie=movie,
        favorites_count=favorites_count
    )

@app.route("/save-movie", methods=["POST"])
def save_external_movie():

    title = request.form.get("title", "").strip()

    if not title:
        flash("Movie title is required", "error")
        return redirect(url_for("hello_movie"))

    movie = search_movie(title)

    if not movie:
        flash("Movie not found", "error")
        return redirect(url_for("hello_movie"))

    result = save_movie(movie)

    if result == "Movie saved successfully":
        flash("Movie saved successfully!", "success")

    elif result == "movie already exists":
        flash("This movie already exists in your collection", "error")

    else:
        flash("Something went wrong while saving the movie", "error")

    return redirect(url_for("hello_movie"))

@app.route("/add-to-favorites/<int:movie_id>", methods=["POST"])
def add_favorite(movie_id):

    result = add_to_favorites(movie_id)

    if result == "Movie added to favorites":
        flash("Movie added to favorites!", "success")
    else:
        flash(result, "error")

    return redirect(request.referrer or url_for("hello_movie"))

@app.route("/favorites")
def favorites_page():

    conn = None
    cursor = None

    try:
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("""
            SELECT movies.*
            FROM movies
            JOIN favorites
            ON movies.id = favorites.movie_id
            ORDER BY movies.id DESC
        """)

        favorites = cursor.fetchall()

        cursor.execute("SELECT COUNT(*) FROM favorites")
        favorites_count = cursor.fetchone()[0]

        return render_template("favorites.html", favorites=favorites, favorites_count=favorites_count)

    except sqlite3.Error:
        logger.exception("Database error in favorites_page")
        return "Database error", 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

@app.route("/remove-from-favorites/<int:movie_id>", methods=["POST"])
def remove_favorite(movie_id):

    result = remove_from_favorites(movie_id)

    if result == "Movie removed from favorites":
        flash("Movie removed from favorites!", "success")
    else:
        flash(result, "error")

    return redirect(url_for("favorites_page"))

@app.route("/")
def hello_movie():

    conn = None
    cursor = None

    search = request.args.get("search", "").strip()

    try:
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        if search:
            cursor.execute("""
                SELECT
                movies.id,
                movies.title,
                movies.year,
                movies.rating,
                movies.genre,
                movies.director,
                movies.poster,
                movies.plot,
                movies.actors,
                CASE
                    WHEN favorites.movie_id IS NOT NULL THEN 1
                    ELSE 0
                END AS is_favorite
            FROM movies
            LEFT JOIN favorites
            ON movies.id = favorites.movie_id
            WHERE movies.title LIKE ?
            ORDER BY movies.id DESC
            """, (f"%{search}%",))

        else:
            cursor.execute("""
            SELECT
            movies.id,
            movies.title,
            movies.year,
            movies.rating,
            movies.genre,
            movies.director,
            movies.poster,
            movies.plot,
            movies.actors,
            CASE
                WHEN favorites.movie_id IS NOT NULL THEN 1
                ELSE 0
            END AS is_favorite
        FROM movies
        LEFT JOIN favorites
        ON movies.id = favorites.movie_id
        ORDER BY movies.id DESC
            """)

        movies = cursor.fetchall()

        cursor.execute("SELECT COUNT(*) FROM favorites")
        favorites_count = cursor.fetchone()[0]

        print("Search value:", repr(search))
        return render_template(
            "index.html",
            movies=movies,
            search=search,
            favorites_count=favorites_count
        )

    except sqlite3.Error:
        logger.exception("Database error in hello_movie")
        return "Database error", 500

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


@app.route("/movies", methods=["GET"])
def movie_list():

    page = request.args.get("page", default=1, type=int)
    limit = request.args.get("limit", default=5, type=int)

    if page < 1:
        return {"error": "Page must be greater than 0"}, 400
    if limit < 1:
        return {"error": "Limit must be greater than 0"}, 400

    offset = (page - 1) * limit

    conn = None
    cursor = None

    try:

        auth_error = check_api_key()

        if auth_error:
            return auth_error
        
        conn = get_connection()
        cursor = conn.cursor()

        title = request.args.get("title")
        year = request.args.get("year", type=int)
        genre = request.args.get("genre")
        director = request.args.get("director")

        if request.args.get("year") is not None and year is None:
            return {"error": "Year must be an integer"}, 400
        
        min_rating = request.args.get("min_rating", type=float)

        if request.args.get("min_rating") is not None and min_rating is None:
            return {"error": "Min rating must be a number"}, 400

        if min_rating is not None and (min_rating < 0 or min_rating > 10):
            return {"error": "Min rating must be between 0 and 10"}, 400

        sort_by = request.args.get("sort_by", "id")
        sort_order = request.args.get("sort_order", "asc")

        allowed_columns =["id", "year", "title", "rating"]

        if sort_by not in allowed_columns:
            return{"error":"Invalid sort column"}, 400

        allowed_orders = ["asc", "desc"]

        if sort_order not in allowed_orders:
            return{"error":"Invalid sort order"}, 400
        
        filters = []
        params = []

        if title:
            filters.append("title LIKE ?")
            params.append(f"%{title}%")

        if year is not None:
            filters.append("year = ?")
            params.append(year)

        if genre:
            filters.append("genre LIKE ?")
            params.append(f"%{genre}%")

        if director:
            filters.append("director LIKE ?")
            params.append(f"%{director}%")

        if min_rating is not None:
            filters.append("rating >= ?")
            params.append(min_rating)

        where_clause = ""

        if filters:
            where_clause = "WHERE " + " AND ".join(filters)

        query = f"""
            SELECT * 
            FROM movies
            {where_clause}
            ORDER BY {sort_by} {sort_order.upper()}
            LIMIT ? OFFSET ?
        """

        query_params = params + [limit, offset]

        cursor.execute(query, query_params)

        movies = cursor.fetchall()

        columns = [column[0] for column in cursor.description]

        result = []

        for movie in movies:
            movie_dict = dict(zip(columns, movie))
            result.append(movie_dict)

        count_query = f"""
        SELECT COUNT(*)
        FROM movies
        {where_clause}
        """
        cursor.execute(count_query, params)

        total = cursor.fetchone()[0]

        total_pages = math.ceil(total / limit)
        
        return {
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": total_pages,
            "movies": result
        }, 200
    
    except sqlite3.Error:
        logger.exception("Database error in movie_list")
        return {"error": "Database error"}, 500

    except Exception:
        logger.exception("Unexpected error in movie_list")
        return {"error": "Internal server error"}, 500

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()

@app.route("/movie/<int:movie_id>")
def movie_detail(movie_id):

    conn = None
    cursor = None

    try:

        auth_error = check_api_key()

        if auth_error:
            return auth_error
        
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""SELECT * FROM movies WHERE id = ?""",(movie_id,))
        movie = cursor.fetchone()

        if not movie:
            return {"error": "Movie not found"}, 404

        columns = [column[0] for column in cursor.description]

        movie = dict(zip(columns, movie))
        
        return movie, 200
    
    except sqlite3.Error:
        logger.exception("Database error in movie_list")
        return {"error": "Database error"}, 500

    except Exception:
        logger.exception("Unexpected error in movie_list")
        return {"error": "Internal server error"}, 500

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()

@app.route("/movie", methods=["POST"])
def add_movie():

    conn = None
    cursor = None

    try:
        auth_error = check_api_key()

        if auth_error:
            return auth_error
        
        conn = get_connection()
        cursor = conn.cursor()

        data = request.json

        validation_error = validate_movie_data(data)

        if validation_error:
            return validation_error
        
        title = data["title"].strip()
        year = data["year"]
        rating = data.get("rating")
        genre = data.get("genre")
        director = data.get("director")
        actors = data.get("actors")
        plot = data.get("plot")

        cursor.execute("SELECT id FROM movies WHERE title = ? AND year = ?",(title, year))
        existing_movie = cursor.fetchone()

        if existing_movie:
            return {"error": "Movie already exists"}, 409

        cursor.execute("""
            INSERT INTO movies
            (title, year, rating, genre, director, actors, plot)
            VALUES(?, ?, ?, ?, ?, ?, ?)
        """, (title, 
            year, 
            rating,
            genre,
            director,
            actors,
            plot,
            )
            )

        movie_id = cursor.lastrowid

        conn.commit()

        cursor.execute("""
        SELECT * FROM movies WHERE id = ?
        """,(movie_id,))
        movie = cursor.fetchone()

        columns = [column[0] for column in cursor.description]

        movie = dict(zip(columns, movie))

        return movie, 201
    
    except sqlite3.Error:
        logger.exception("Database error in movie_list")
        return {"error": "Database error"}, 500

    except Exception:
        logger.exception("Unexpected error in movie_list")
        return {"error": "Internal server error"}, 500

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()

@app.route("/movie/<int:movie_id>", methods=["DELETE"])
def delete_movie(movie_id):

    conn = None
    cursor = None

    try:
        auth_error = check_api_key()

        if auth_error:
            return auth_error
        
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM movies WHERE id = ?",(movie_id,))
        movie = cursor.fetchone()

        if not movie:
            return {"error": "Movie not found"}, 404

        cursor.execute("DELETE FROM movies WHERE id = ?",(movie_id,))

        conn.commit()

        return {
            "message": "Movie deleted",
                "movie_id": movie_id
            }, 200
    
    except sqlite3.Error:
        logger.exception("Database error in movie_list")
        return {"error": "Database error"}, 500

    except Exception:
        logger.exception("Unexpected error in movie_list")
        return {"error": "Internal server error"}, 500

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()

@app.route("/movie/<int:movie_id>", methods=["PUT"])
def update_movie(movie_id):

    conn = None
    cursor = None

    try:

        auth_error = check_api_key()

        if auth_error:
            return auth_error
        
        conn = get_connection()
        cursor = conn.cursor()

        data = request.json

        validation_error = validate_movie_data(data)

        if validation_error:
            return validation_error

        title = data["title"].strip()
        year = data["year"]
        rating = data.get("rating")
        genre = data.get("genre")
        director = data.get("director")
        actors = data.get("actors")
        plot = data.get("plot")

        cursor.execute("SELECT * FROM movies WHERE id = ?",(movie_id,))
        movie = cursor.fetchone()

        if not movie:
            return {"error": "Movie not found"}, 404

        cursor.execute("""
        SELECT id FROM movies
        WHERE title = ? AND year = ? AND id != ?
        """,(title, year, movie_id)
        )

        existing_movie = cursor.fetchone()

        if existing_movie:
            return {"error": "Movie already exists"}, 409

        cursor.execute("""
        UPDATE movies
        SET title = ?, 
        year = ?, 
        rating = ?,
        genre = ?,
        director = ?,
        actors = ?,
        plot = ?
        WHERE id = ?
        """,(title, 
            year,
            rating,
            genre,
            director,
            actors,
            plot,
            movie_id))

        conn.commit()

        cursor.execute("SELECT * FROM movies WHERE id = ?",(movie_id,))
        movie = cursor.fetchone()
        columns = [column[0] for column in cursor.description]
        movie = dict(zip(columns, movie))

        return movie, 200

    except sqlite3.Error:
        logger.exception("Database error in movie_list")
        return {"error": "Database error"}, 500

    except Exception:
        logger.exception("Unexpected error in movie_list")
        return {"error": "Internal server error"}, 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

@app.route("/movie/<int:movie_id>", methods=["PATCH"])
def patch_movie(movie_id):

    conn = None 
    cursor = None

    try:

        auth_error = check_api_key()

        if auth_error:
            return auth_error

        conn = get_connection()
        cursor = conn.cursor()

        data = request.json

        if not isinstance(data, dict):
            return{"error": "JSON must be an object"}, 400

        if not data:
            return {"error": "JSON is required"}, 400

        allowed_fields = [
            "title",
            "year",
            "rating",
            "genre",
            "director",
            "actors",
            "plot"
        ]

        for field in data:
            if field not in allowed_fields:
                return {"error": "Invalid field"}, 400

        cursor.execute("SELECT * FROM movies WHERE id = ?", (movie_id,))
        movie = cursor.fetchone()

        if not movie:
            return {"error": "Movie not found"}, 404

        if "title" in data:
            if not isinstance(data["title"], str):
                return {"error": "Title must be a string"}, 400

            if not data["title"].strip():
                return {"error": "Title is required"}, 400

        if "year" in data:
            if isinstance(data["year"], bool) or not isinstance(data["year"], int):
                return{"error": "Year is not a integer"}, 400

            if data["year"] < 1800 or data["year"] > 2026:
                return{"error": "Year must be between 1800 and 2026"}, 400

        if "rating" in data:
            if data["rating"] is not None:
                if isinstance(data["rating"], bool) or not isinstance(data["rating"], (int, float)):
                    return {"error": "Rating must be a number"}, 400

                if data["rating"] < 0 or data["rating"] > 10:
                    return {"error": "Rating must be between 0 and 10"}, 400

        for field in ["genre", "director", "actors", "plot"]:
            if field in data and data[field] is not None:
                if not isinstance(data[field], str):
                    return {"error": f"{field} must be a string"}, 400

        if "title" in data:
            new_title = data["title"].strip()
        else:
            new_title = movie[1]

        if "year" in data:
            new_year = data["year"]
        else:
            new_year = movie[2]

        cursor.execute("""
            SELECT *
            FROM movies
            WHERE title = ? AND year = ?
        """, (new_title, new_year))

        existing_movie = cursor.fetchone()

        if existing_movie and existing_movie[0] != movie_id:
            return {"error": "A movie with this title and year already exists"}, 409


        fields_to_update = []
        values = []

        for field in allowed_fields:
            if field in data:

                fields_to_update.append(field)

                if field == "title":
                    values.append(new_title)
                else:
                    values.append(data[field])

        set_parts = []

        for field in fields_to_update:
            set_parts.append(f"{field} = ?")

        set_clause = ",".join(set_parts)

        values.append(movie_id)

        cursor.execute(f"""
            UPDATE movies
            SET {set_clause}
            WHERE id = ?
        """,values)

        conn.commit()

        cursor.execute("""
            SELECT * 
            FROM movies
            WHERE id = ?
        """, (movie_id,))

        movie = cursor.fetchone()

        if not movie:
            return {"error": "Movie not found"}, 404

        columns = [column[0] for column in cursor.description]

        movie = dict(zip(columns, movie))

        return movie, 200

    except sqlite3.Error:
        logger.exception("Database error in movie_list")
        return {"error": "Database error"}, 500

    except Exception:
        logger.exception("Unexpected error in movie_list")
        return {"error": "Internal server error"}, 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
        
@app.route("/movies/sort")
def sort_movie():

    by = request.args.get("by")
    order = request.args.get("order")

    allowed_columns = ["title", "year", "rating"]
    allowed_order = ["asc", "desc"]

    if by not in allowed_columns:
        return {"error": "Invalid sort column"}, 400
    if order not in allowed_order:
        return {"error": "Invalid sort order"}, 400

    conn = None
    cursor = None

    try:

        auth_error = check_api_key()
        
        if auth_error:
            return auth_error
        
        conn = get_connection()
        cursor = conn.cursor()

        query = f"SELECT * FROM movies ORDER BY {by} {order.upper()}"

        cursor.execute(query)
        movies = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

        movies = [
            dict(zip(columns, movie))
            for movie in movies
        ]

        return movies, 200

    except sqlite3.Error:
        logger.exception("Database error in movie_list")
        return {"error": "Database error"}, 500

    except Exception:
        logger.exception("Unexpected error in movie_list")
        return {"error": "Internal server error"}, 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == "__main__":
    app.run(debug=True)