n = int(input("Enter number of elements: "))
lst = []

for i in range(n):
    lst.append(int(input("Enter number: ")))

t = tuple(lst)
avg = sum(t) / len(t)
print("Average =", avg)
