n = 0
lis = []

while n <= 100:
    if n % 5 == 0 or n % 7 == 0:
        lis.append(n)
    n += 1

print("count: ", len(lis))
print(lis)
