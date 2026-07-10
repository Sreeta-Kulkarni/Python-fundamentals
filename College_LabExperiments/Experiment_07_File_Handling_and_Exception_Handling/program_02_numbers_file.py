f = open("numbers.txt", "r")
numbers = list(map(int, f.read().splitlines()))

max_num = max(numbers) if numbers else None
average = sum(numbers) / len(numbers) if numbers else None
greater_than_100 = len([num for num in numbers if num > 100])

print("Max number:", max_num)
print("Average:", average)
print("Count of numbers greater than 100:", greater_than_100)
f.close()
