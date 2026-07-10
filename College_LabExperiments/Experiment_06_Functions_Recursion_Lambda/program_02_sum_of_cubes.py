def sum_of_cubes(n):
    total = 0
    for i in range(1, n):
        total = total + (i * i * i)
    return total


num = int(input("Enter a positive integer: "))
if num > 0:
    print("Sum of cubes: ", sum_of_cubes(num))
else:
    print("Please enter a positive integer.")
