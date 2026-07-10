a = int(input("Enter a number: "))
b = int(input("Enter other number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print(a, "is greatest")
elif b > a and b > c:
    print(b, "is greatest")
elif c > a and c > b:
    print(c, "is greatest")
else:
    print("All numbers are equal or two numbers are equal")
