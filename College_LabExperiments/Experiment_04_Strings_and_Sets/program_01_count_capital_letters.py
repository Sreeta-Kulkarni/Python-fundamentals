str_in = input("Enter a string: ")
count = 0

for ch in str_in:
    if ch.isupper():
        count += 1

print("Number of capital letters: ", count)
