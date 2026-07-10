def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def print_fibonacci(count, n=0):
    if n == count:
        return
    print(fibonacci(n), end=" ")
    print_fibonacci(count, n + 1)


num = int(input("Enter number of terms: "))
if num > 0:
    print_fibonacci(num)
else:
    print("Please enter a positive integer.")
