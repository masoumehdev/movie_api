from database import create_database
from api import search_movie
from manager import (
    save_movie,
    show_movies, 
    show_movie_info,
    search_saved_movie, 
    delete_movie, 
    edit_movie,
    sort_movies,
    add_to_favorites,
    show_favorites,
    remove_from_favorites
    )

create_database()

def get_movie_id():
    while True:
        try:
            movie_id = int(input("Enter movie ID (0 to cancel): "))

            if movie_id == 0:
                return None

            if movie_id < 0:
                print("ID must be a positive number.")
                continue

            return movie_id

        except ValueError:
            print("Enter a valid movie ID.")

while True:
    print("""
    1. Search movie
    2. Show movie
    3. Search saved movie
    4. Delete movie
    5. Edit movie 
    6. Sort movies
    7. Add to favorites
    8. Show favorites
    9. Remove from favorites
    0. Exit
    """)

    while True:
        try:
            choice = int(input("Enter your selection:"))
        except ValueError:
            print("Enter a valid number")
            continue

        if choice not in range(0, 10):
            print("Enter a valid number")
            continue

        break

    if choice == 1:
        title = input("Enter movie title: ").strip()
        data = search_movie(title)

        if data:
            resalt = save_movie(data)
            print(resalt)
    elif choice == 2:
        show_movies()
    elif choice == 3:
        search_saved_movie()
    elif choice == 4:
        delete_movie()
    elif choice == 5:
        edit_movie()
    elif choice == 6:
        sort_movies()
    elif choice == 7:
        movie_id = get_movie_id()

        if movie_id is not None:
            result = add_to_favorites(movie_id)
            print(result)
        else:
            print("Operation cancelled.")
    elif choice == 8:
        favorites = show_favorites()

        if isinstance(favorites, str):
            print(favorites)

        elif not favorites:
            print("No favorite movies found.")

        else:
            for movie in favorites:
                show_movie_info(movie)
    elif choice == 9:
        movie_id = get_movie_id()

        if movie_id is not None:
            result = remove_from_favorites(movie_id)
            print(result)
        else:
            print("Operation cancelled.")
    elif choice == 0:
        break