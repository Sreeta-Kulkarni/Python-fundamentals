n = int(input("Enter a number: "))
orig = n
rev = 0

while n > 0:
    t = n % 10
    rev = rev * 10 + t
    n = n // 10

if rev == orig:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
