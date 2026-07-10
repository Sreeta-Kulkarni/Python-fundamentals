str_in = input("Enter a string: ")
str_in = str_in.lower()
shabd = str_in.split()
special_shabd = set(shabd)

print("Number of unique words: ", len(special_shabd))
