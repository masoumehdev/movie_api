import requests
from dotenv import load_dotenv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_PATH)

def search_movie(title):

    api_key = os.getenv("OMDB_API_KEY")

    if not api_key:
        return None

    url = "https://www.omdbapi.com/"

    params = {
        "apikey": api_key,
        "t": title,
        "plot": "full"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return
    
    data = response.json()
    if data["Response"] == "False":
        return 

    return data