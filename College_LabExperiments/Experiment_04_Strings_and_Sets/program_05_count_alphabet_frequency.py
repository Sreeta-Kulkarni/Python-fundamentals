str_in = input("enter a string: ")
str_in = str_in.lower()
count = {}

for ch in str_in:
    if ch.isalpha():
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

print(count)
