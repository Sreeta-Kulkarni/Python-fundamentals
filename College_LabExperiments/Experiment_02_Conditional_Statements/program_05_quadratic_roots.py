a = int(input("Enter coefficient of x^2: "))
b = int(input("Enter coefficient of x: "))
c = int(input("Enter the constant: "))

d = b ** 2 - 4 * a * c

if d > 0:
    r_1 = (-b + (d ** 0.5)) / (2 * a)
    r_2 = (-b - (d ** 0.5)) / (2 * a)
    print("Roots are: ", r_1, r_2)
elif d == 0:
    r_1 = -b / (2 * a)
    print("Roots are equal: ", r_1)
else:
    print("Roots are imaginary.")
