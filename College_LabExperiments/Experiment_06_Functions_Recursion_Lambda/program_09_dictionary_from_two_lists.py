n = int(input("Enter number of elements: "))
list1 = []
list2 = []

print("Enter elements for List 1 (Keys):")
for i in range(n):
    x = input()
    list1.append(x)

print("Enter elements for List 2 (Values):")
for i in range(n):
    y = input()
    list2.append(y)

d = {}
for i in range(n):
    d[list1[i]] = list2[i]

print("Generated Dictionary:", d)
