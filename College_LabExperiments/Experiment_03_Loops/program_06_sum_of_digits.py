n = int(input("Enter a number: "))
total = 0

while n > 0:
    t = n % 10
    total = total + t
    n = n // 10

print(total)
