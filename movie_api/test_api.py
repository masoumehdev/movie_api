import requests


# # GET all movies
# response = requests.get(
#     "http://127.0.0.1:5000/movies"
# )

# print("GET /movies")
# print(response.status_code)
# print(response.text)


# # GET one movie
# response = requests.get(
#     "http://127.0.0.1:5000/movie/1"
# )

# print("\nGET /movie/1")
# print(response.status_code)
# print(response.text)


# # POST a new movie
# movie = {
#     "title": "Interstellar1",
#     "year": 2014
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json=movie
# )

# print("\nPOST /movie")
# print(response.status_code)
# print(response.text)


# # PUT movie
# movie = {
#     "title": "Interstellar Updated",
#     "year": 2015
# }

# response = requests.put(
#     "http://127.0.0.1:5000/movie/4",
#     json=movie
# )

# print("\nPUT /movie/4")
# print(response.status_code)
# print(response.text)


# # DELETE movie
# response = requests.delete(
#     "http://127.0.0.1:5000/movie/4"
# )

# print("\nDELETE /movie/4")
# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movie/999"
# )

# print("\nGET / movie/999")
# print(response.status_code)
# print(response.text)

# movie = {
#     "year": 2020
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json=movie
# )

# print("\nPOST /movie without title")
# print(response.status_code)
# print(response.text)

# movie = {
#     "title": "Test Movie",
#     "year": "2020"
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json=movie
# )

# print("\nPOST /movie with invalid year")
# print(response.status_code)
# print(response.text)

# movie = {
#     "title": "Test Movie",
#     "year": 2020
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie/999",
#     json=movie
# )

# print("\nPOST /movie/999")
# print(response.status_code)
# print(response.text)

# response = requests.delete(
#     "http://127.0.0.1:5000/movie/999"
# )

# print("\nDELETE /movie/999")
# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies?title=ava"
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies?year=2014"
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies/sort",
#     params={
#         "by": "year",
#         "order": "asc"
#     }
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "page": 1,
#         "limit" : 2
#     }
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "title": "Inception",
#         "page": 1,
#         "limit" : 2
#     }
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "title": "2010",
#         "page": 1,
#         "limit" : 2
#     }
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "page": 1,
#         "limit": 2
#     }
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "year": 2010,
#         "page": 1,
#         "limit": 2
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "title":"Inception",
#         "year": 2010,
#         "min_rating": 8
#     }
# )

# print(response.status_code)
# print(response.json())

# data={
#     "title":"Interstellar",
#     "year": 2014
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json=data
# )

# print(response.status_code)
# # print(response.headers)
# print(response.text)

# data = {
#     "title": "Inception",
#     "year": 2010
# }

# response = requests.put(
#     "http://127.0.0.1:5000/movie/9",
#     json=data
# )

# print(response.status_code)
# print(response.text)


# data = {
#     "title": "   The Matrix   ",
#     "year": 1999
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json=data
# )

# print(response.status_code)
# print(response.json())

# data = {
#     "title": "   The Matrix Updated   ",
#     "year": 1999
# }

# response = requests.put(
#     "http://127.0.0.1:5000/movie/10",
#     json=data
# )

# print(response.status_code)
# print(response.json())

# data = {
#     "title": "The Dark Knight",
#     "year": 2008,
#     "rating": 9
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json=data
# )

# print(response.status_code)
# print(response.json())

# data = {
#     "title": "test movie",
#     "year": 2020,
#     "rating": 15
# }

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json=data
# )

# print(response.status_code)
# print(response.json())

# data = {
#     "title": "My Test Film 999",
#     "year": 2023,
#     "rating": 15
# }

# response = requests.put(
#     "http://127.0.0.1:5000/movie/5",
#     json=data
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies?min_rating=8"
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "sort_by": "year",
#         "sort_order": "asc",
#         "limit": 100
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "genre": "Action",
#         "min_rating": 8,
#         "sort_by": "rating",
#         "sort_order": "desc",
#         "page":1,
#         "limit": 2
#     }
# )

# print(response.status_code)
# print(response.text)

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     params={
#         "director": "Nolan",
#         "min_rating": 8.8,
#         "sort_by": "year",
#         "sort_order": "desc"
#     }
# )

# print(response.status_code)
# print(response.text)

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     json={
#         "title": "Test Movie",
#         "year": 2025,
#         "rating": 7
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     headers={"X-API-Key": "wrong-key"},
#     json={
#         "title": "Test Movie",
#         "year": 2025,
#         "rating": 7
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.post(
#     "http://127.0.0.1:5000/movie",
#     headers={"X-API-Key": "my-secret-key"},
#     json={
#         "title": "Test Movie",
#         "year": 2025,
#         "rating": 7
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.put(
#     "http://127.0.0.1:5000/movie/1",
#     json={
#         "title": "Inception Updated",
#         "year": 2010,
#         "rating": 9
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.put(
#     "http://127.0.0.1:5000/movie/1",
#     headers={"X-API-Key": "wrong-key"},
#     json={
#         "title": "Inception Updated",
#         "year": 2010,
#         "rating": 9
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.put(
#     "http://127.0.0.1:5000/movie/1",
#     headers={"X-API-Key": "my-secret-key"},
#     json={
#         "title": "Inception Updated",
#         "year": 2010,
#         "rating": 9
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.patch(
#     "http://127.0.0.1:5000/movie/1",
#     headers={"X-API-Key": "wrong-key"},
#     json={
#         "rating": 8
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.patch(
#     "http://127.0.0.1:5000/movie/1",
#     headers={"X-API-Key": "my-secret-key"},
#     json={
#         "title": "Avatar",
#         "year": 2009
#     }
# )

# print(response.status_code)
# print(response.json())

# response = requests.get(
#     "http://127.0.0.1:5000/movies",
#     headers={"X-API-Key": "my-secret-key"}
# )

# print(response.status_code)
# print(response.json())

# response = requests.get(
#     "http://127.0.0.1:5000/movie/1",
#     headers={"X-API-Key": "my-secret-key"}
# )

# print(response.status_code)
# print(response.json())

response = requests.get(
    "http://127.0.0.1:5000/movies/sort?by=rating&order=desc",
    headers={"X-API-Key": "my-secret-key"}
)

print(response.status_code)
print(response.json())