n = int(input("Enter number of students: "))
students = {}

for i in range(n):
    name = input("Enter name: ")
    city = input("Enter city: ")
    students[name] = city

print("\nAll Student Names:")
for name in students.keys():
    print(name)

print("\nAll City Names:")
for city in students.values():
    print(city)

print("\nStudent Name and City:")
for name, city in students.items():
    print(name, "->", city)

city_count = {}
for city in students.values():
    if city in city_count:
        city_count[city] += 1
    else:
        city_count[city] = 1

print("\nNumber of Students in Each City:")
for city, count in city_count.items():
    print(city, ":", count)
