num = int(input("enter number: "))
a = 0
b = 1

while num > 0:
    print(a)
    temp = a
    a = a + b
    b = temp
    num = num - 1
