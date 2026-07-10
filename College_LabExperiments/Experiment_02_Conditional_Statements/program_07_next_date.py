date = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))

numberofdays = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    numberofdays[1] = 29

date += 1
if date > numberofdays[month - 1]:
    date = 1
    month += 1
if month > 12:
    month = 1
    year += 1

print("Next date: ", date, month, year)
