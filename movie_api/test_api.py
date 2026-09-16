import requests

BASE_URL = "http://127.0.0.1:5000"
API_KEY = "my-secret-key"

HEADERS = {
    "X-API-Key": API_KEY
}


# Test 1: Get all movies
response = requests.get(
    f"{BASE_URL}/movies",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 1 passed: Get all movies")

# Test 2: Get one movie
response = requests.get(
    f"{BASE_URL}/movie/1",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 2 passed: Get one movie")

# Test 3: Get missing movie
response = requests.get(
    f"{BASE_URL}/movie/99999",
    headers=HEADERS
)

assert response.status_code == 404

print("Test 3 passed: Get missing movie")

# Test 4: Add and delete a test movie
movie_data = {
    "title": "Test Movie 2026",
    "year": 2026,
    "rating": 8.5
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

print("Test 4 passed: Add a new movie")

# Delete the test movie
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 4 cleanup passed: Test movie deleted")

# Test 5: Add movie without API key
response = requests.post(
    f"{BASE_URL}/movie",
    json={
        "title": "Unauthorized Movie",
        "year": 2026,
        "rating": 8.0
    }
)

assert response.status_code == 401

print("Test 5 passed: API key required")

# Test 6: Invalid movie data
response = requests.post(
    f"{BASE_URL}/movie",
    json={
        "title": "Invalid Movie",
        "year": 2026,
        "rating": 15
    },
    headers=HEADERS
)

assert response.status_code == 400

print("Test 6 passed: Invalid movie data")

# Test 7: Update an existing movie with PUT
response = requests.get(
    f"{BASE_URL}/movie/1",
    headers=HEADERS
)

assert response.status_code == 200

original_movie = response.json()

print("PUT setup passed: Original movie retrieved")

# Update the movie with PUT
updated_movie = {
    "title": "Updated Movie Test",
    "year": 2024,
    "rating": 9.0,
    "genre": "Test",
    "director": "Test Director",
    "actors": "Test Actor",
    "plot": "Test plot"
}

response = requests.put(
    f"{BASE_URL}/movie/1",
    json=updated_movie,
    headers=HEADERS
)

assert response.status_code == 200

print("Test 7 passed: Update movie with PUT")

# Restore the original movie
response = requests.put(
    f"{BASE_URL}/movie/1",
    json=original_movie,
    headers=HEADERS
)

assert response.status_code == 200

print("Test 7 cleanup passed: Original movie restored")

# Test 8: Update one field with PATCH
response = requests.get(
    f"{BASE_URL}/movie/1",
    headers=HEADERS
)

assert response.status_code == 200

original_movie = response.json()

print("PATCH setup passed: Original movie retrieved")

# Update one field with PATCH
response = requests.patch(
    f"{BASE_URL}/movie/1",
    json={"rating": 9.5},
    headers=HEADERS
)

assert response.status_code == 200

print("Test 8 passed: Update one field with PATCH")

# Restore the original movie
response = requests.put(
    f"{BASE_URL}/movie/1",
    json=original_movie,
    headers=HEADERS
)

assert response.status_code == 200

print("Test 8 cleanup passed: Original movie restored")

# Test 9: Delete a movie
movie_data = {
    "title": "DELETE Test Movie 2",
    "year": 2026,
    "rating": 8.0
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

print("DELETE setup passed: Test movie created")

response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 9 passed: Delete movie")

# Test 10: Delete a missing movie
response = requests.delete(
    f"{BASE_URL}/movie/99999",
    headers=HEADERS
)

assert response.status_code == 404

print("Test 10 passed: Delete missing movie")

# Test 11: Duplicate movie
movie_data = {
    "title": "Duplicate Test Movie",
    "year": 2026,
    "rating": 8.0
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 409

print("Test 11 passed: Duplicate movie rejected")

# Clean up
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 11 cleanup passed: Test movie deleted")

# Test 12: Pagination
response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "page": 1,
        "limit": 2
    },
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

assert data["page"] == 1
assert data["limit"] == 2
assert len(data["movies"]) <= 2

print("Test 12 passed: Pagination")

# Test 13: Filter by title
movie_data = {
    "title": "Filter Test Movie",
    "year": 2026,
    "rating": 8.0
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

response = requests.get(
    f"{BASE_URL}/movies",
    params={"title": "Filter Test"},
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

assert data["total"] >= 1

for movie in data["movies"]:
    assert "filter test" in movie["title"].lower()

print("Test 13 passed: Filter by title")

# Clean up
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 13 cleanup passed: Test movie deleted")

# Test 14: Filter by year
movie_data = {
    "title": "Year Filter Test Movie",
    "year": 2024,
    "rating": 8.0
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

response = requests.get(
    f"{BASE_URL}/movies",
    params={"year": 2024},
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

assert data["total"] >= 1

for movie in data["movies"]:
    assert movie["year"] == 2024

print("Test 14 passed: Filter by year")


# Clean up
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 14 cleanup passed: Test movie deleted")

# Test 15: Filter by minimum rating
movie_data = {
    "title": "Rating Filter Test Movie",
    "year": 2026,
    "rating": 9.0
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

response = requests.get(
    f"{BASE_URL}/movies",
    params={"min_rating": 8.5},
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

assert data["total"] >= 1

for movie in data["movies"]:
    assert movie["rating"] >= 8.5

print("Test 15 passed: Filter by minimum rating")

# Clean up
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 15 cleanup passed: Test movie deleted")

# Test 16: Filter by genre
movie_data = {
    "title": "Genre Filter Test Movie",
    "year": 2026,
    "rating": 8.0,
    "genre": "TestGenre"
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

response = requests.get(
    f"{BASE_URL}/movies",
    params={"genre": "TestGenre"},
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

assert data["total"] >= 1

for movie in data["movies"]:
    assert movie["genre"] == "TestGenre"

print("Test 16 passed: Filter by genre")

# Clean up
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 16 cleanup passed: Test movie deleted")

# Test 17: Filter by director
movie_data = {
    "title": "Director Filter Test Movie",
    "year": 2026,
    "rating": 8.0,
    "director": "Test Director"
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

response = requests.get(
    f"{BASE_URL}/movies",
    params={"director": "Test Director"},
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

assert data["total"] >= 1

for movie in data["movies"]:
    assert movie["director"] == "Test Director"

print("Test 17 passed: Filter by director")

# Clean up
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 17 cleanup passed: Test movie deleted")

# Test 18: Sort by rating descending
response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "sort_by": "rating",
        "sort_order": "desc"
    },
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

ratings = [
    movie["rating"]
    for movie in data["movies"]
    if movie["rating"] is not None
]

assert ratings == sorted(ratings, reverse=True)

print("Test 18 passed: Sort by rating descending")

# Test 19: Sort by rating ascending

response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "sort_by": "rating",
        "sort_order": "asc"
    },
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

ratings = [
    movie["rating"]
    for movie in data["movies"]
    if movie["rating"] is not None
]

assert ratings == sorted(ratings)

print("Test 19 passed: Sort by rating ascending")

# Test 20: Sort by year descending

response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "sort_by": "year",
        "sort_order": "desc"
    },
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

years = [
    movie["year"]
    for movie in data["movies"]
]

assert years == sorted(years, reverse=True)

print("Test 20 passed: Sort by year descending")

# Test 21: Sort by title ascending
response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "sort_by": "title",
        "sort_order": "asc"
    },
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

titles = [
    movie["title"]
    for movie in data["movies"]
]

assert titles == sorted(titles, key=str.lower)

print("Test 21 passed: Sort by title ascending")

# Test 22: Combine multiple filters

movie_data = {
    "title": "Combined Filter Test Movie",
    "year": 2026,
    "rating": 9.0,
    "genre": "TestGenre"
}

response = requests.post(
    f"{BASE_URL}/movie",
    json=movie_data,
    headers=HEADERS
)

assert response.status_code == 201

movie_id = response.json()["id"]

response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "genre": "TestGenre",
        "min_rating": 8.5
    },
    headers=HEADERS
)

assert response.status_code == 200

data = response.json()

assert data["total"] >= 1

for movie in data["movies"]:
    assert movie["genre"] == "TestGenre"
    assert movie["rating"] >= 8.5

print("Test 22 passed: Combine multiple filters")

# Clean up
response = requests.delete(
    f"{BASE_URL}/movie/{movie_id}",
    headers=HEADERS
)

assert response.status_code == 200

print("Test 22 cleanup passed: Test movie deleted")

# Test 23: Invalid pagination
response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "page": 0,
        "limit": 5
    },
    headers=HEADERS
)

assert response.status_code == 400

print("Test 23 passed: Invalid pagination rejected")

# Test 24: Invalid year filter
response = requests.get(
    f"{BASE_URL}/movies",
    params={
        "year": "abc"
    },
    headers=HEADERS
)

assert response.status_code == 400

print("Test 24 passed: Invalid year filter rejected")

# Test 25: Invalid API key
response = requests.get(
    f"{BASE_URL}/movies",
    headers={"X-API-Key": "wrong-api-key"}
)

assert response.status_code == 401

print("Test 25 passed: Invalid API key rejected")

