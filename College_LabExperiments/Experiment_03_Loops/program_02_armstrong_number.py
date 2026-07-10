num = int(input("enter number: "))
digits = 0
orig = num

while num > 0:
    digits += 1
    num = num // 10

num = orig
total = 0
while num > 0:
    t = num % 10
    total += t ** digits
    num = num // 10

if total == orig:
    print("It is armstrong")
else:
    print("It is not armstrong")
