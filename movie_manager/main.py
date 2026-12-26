from database import create_database
from api import search_movie
from manager import (
    save_movie,
    show_movies, 
    search_saved_movie, 
    delete_movie, 
    edit_movie,
    sort_movies,
    add_to_favorites,
    show_favorites,
    remove_from_favorites
    )

create_database()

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
        data = search_movie()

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
        add_to_favorites()
    elif choice == 8:
        show_favorites()
    elif choice == 9:
        remove_from_favorites()
    elif choice == 0:
        break