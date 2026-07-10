str1 = set(input("Enter fruits in s1: ").split())
str2 = set(input("Enter fruits in s2: ").split())

print("Common Fruits: ", str1 & str2)
print("In s1 but not in s2: ", str1 - str2)
print("All Fruits: ", str1 | str2)
