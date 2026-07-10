n = int(input("enter number of movies: "))
movies = {}

for i in range(n):
    print("\nEnter details for movie", i + 1)
    name = input("Movie Name: ")
    year = int(input("Year of Release: "))
    director = input("Director Name: ")
    cost = float(input("Production Cost: "))
    collection = float(input("Collection Made: "))

    movies[name] = {
        "year": year,
        "director": director,
        "cost": cost,
        "collection": collection
    }

print("\nAll Movie Details:")
for name, details in movies.items():
    print("\nMovie Name:", name)
    for key, value in details.items():
        print(key, ":", value)

print("\nMovies Released Before 2015:")
for name, details in movies.items():
    if details["year"] < 2015:
        print(name)

print("\nMovies That Made Profit:")
for name, details in movies.items():
    if details["collection"] > details["cost"]:
        print(name)

search_director = input("\nEnter director name to search: ")
print("\nMovies Directed by", search_director, ":")
for name, details in movies.items():
    if details["director"].lower() == search_director.lower():
        print(name)
