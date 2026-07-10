def find_max_min(numbers):
    maximum = numbers[0]
    minimum = numbers[0]

    for num in numbers:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

    return maximum, minimum


n = int(input("Enter number of elements: "))
lst = []

for i in range(n):
    lst.append(int(input("Enter number: ")))

max_val, min_val = find_max_min(lst)
print("Maximum Value:", max_val)
print("Minimum Value:", min_val)
