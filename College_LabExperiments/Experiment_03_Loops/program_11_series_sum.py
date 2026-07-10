n = int(input("Enter n: "))
total = 0.0

for i in range(1, n + 1):
    total += 1 / i

print(f"The sum of the series up to 1/{n} is: {total:.4f}")
