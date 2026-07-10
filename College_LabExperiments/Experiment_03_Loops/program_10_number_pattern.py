print("123454321")

for i in range(4, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")

    star = 5 - i
    print("*" * star, end="")

    for k in range(i, 0, -1):
        print(k, end="")

    print()
