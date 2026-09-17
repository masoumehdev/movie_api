# Movie API

A RESTful API for managing movie data, built with Flask and SQLite.

This project provides endpoints for creating, retrieving, updating, deleting, filtering, sorting, and paginating movies.

## Technologies

* Python
* Flask
* SQLite
* Requests
* python-dotenv
* REST API
* Git & GitHub


## Features

* Create, read, update, and delete movies (CRUD)
* Partial updates with PATCH
* API key authentication
* Input validation
* Pagination
* Filtering by title, year, genre, director, and minimum rating
* Sorting by title, year, rating, and ID
* Duplicate movie prevention
* Error handling
* Logging

## API Endpoints

| Method | Endpoint       | Description                                            |
| ------ | -------------- | ------------------------------------------------------ |
| GET    | `/movies`      | Get all movies with pagination, filtering, and sorting |
| GET    | `/movie/<id>`  | Get a single movie                                     |
| POST   | `/movie`       | Create a new movie                                     |
| PUT    | `/movie/<id>`  | Update a movie                                         |
| PATCH  | `/movie/<id>`  | Partially update a movie                               |
| DELETE | `/movie/<id>`  | Delete a movie                                         |
| GET    | `/movies/sort` | Sort movies                                            |

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/masoumehdev/movie_api.git
cd movie_api
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install flask requests python-dotenv
```

### 4. Configure the API key

Create a `.env` file in the `movie_api` folder:

```env
API_KEY=your-secret-key
```

Do not commit the `.env` file to GitHub.

### 5. Run the API

```bash
python app.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```
## Authentication

This API uses an API key for authentication.

The API key must be sent in the request header:

```text
X-API-Key: your-secret-key
```

### Example Request

```python
import requests

response = requests.get(
    "http://127.0.0.1:5000/movies",
    headers={
        "X-API-Key": "your-secret-key"
    }
)

print(response.json())
```
## Testing

The project includes a manual test suite covering the main API functionality.

The test suite checks:

* CRUD operations
* API key authentication
* Input validation
* Pagination
* Filtering
* Sorting
* Duplicate prevention
* Error handling

To run the tests:

```bash
python movie_api/test_api.py
```

All tests currently pass successfully.


## Project Structure

```text
movie_project/
├── movie_api/
│   ├── app.py
│   ├── test_api.py
│   └── .gitignore
│
├── movie_manager/
│   ├── api.py
│   ├── database.py
│   ├── main.py
│   ├── manager.py
│   ├── movie.db
│   └── requirements.txt
│
├── .gitignore
└── README.md
```
