f = open("city.txt", "r")
cities = [line.split() for line in f.read().splitlines()]
f.close()

print("Details of all cities:")
for city in cities:
    print(f"City: {city[0]}, Population: {city[1]} lakhs, Area: {city[2]} sq KM")

print("\nCities with population more than 10 Lakhs:")
for city in cities:
    if float(city[1]) > 10:
        print(city[0])

total_area = sum(float(city[2]) for city in cities)
print(f"\nSum of areas of all cities: {total_area} sq KM")
