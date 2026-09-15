import requests
from dotenv import load_dotenv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_PATH)

def search_movie():

    while True:
        title = input("Enter movie title: ")

        if not title:
            print("Title cannot be empty")
            continue

        break

    api_key = os.getenv("OMDB_API_KEY")

    url = "https://www.omdbapi.com/"

    params = {
        "apikey": api_key,
        "t": title,
        "plot": "full"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
    except requests.RequestException:
        print("Unable to connect to the movie service")
        return
    
    data = response.json()
    if data["Response"] == "False":
        print("Movie not found")
        return 
    
    return data