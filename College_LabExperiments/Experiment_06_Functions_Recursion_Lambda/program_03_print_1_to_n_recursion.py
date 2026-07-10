def print_numbers(n):
    if n == 0:
        return
    print_numbers(n - 1)
    print(n)


num = int(input("Enter a positive integer: "))
if num > 0:
    print_numbers(num)
else:
    print("Please enter a positive integer.")
