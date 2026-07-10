n = int(input("Enter the number: "))
i = 1
factorial = 1

if n == 1 or n == 0:
    print("Factorial is 1.")
else:
    while i <= n:
        factorial = factorial * i
        i += 1
    print(factorial)
