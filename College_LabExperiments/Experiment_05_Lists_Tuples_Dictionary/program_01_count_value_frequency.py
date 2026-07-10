n = int(input("Enter a value: "))
lst = []

for i in range(n):
    x = int(input("Enter value(0-3): "))
    lst.append(x)

for i in range(4):
    print(i, "occured", lst.count(i), "times")
