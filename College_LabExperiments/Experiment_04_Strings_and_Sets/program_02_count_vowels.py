str_in = input("Enter a string: ")
vow = "aeiouAEIOU"
count = 0

for ch in str_in:
    if ch in vow:
        count += 1

print("Number of vowels: ", count)
