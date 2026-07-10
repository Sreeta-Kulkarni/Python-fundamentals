str_in = input("Enter a string: ")
sub = input("Enter substring: ")
count = 0

for i in range(len(str_in) - len(sub) + 1):
    if str_in[i:i + len(sub)] == sub:
        count += 1

print("Occurences: ", count)
