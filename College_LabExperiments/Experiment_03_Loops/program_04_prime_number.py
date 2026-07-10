n = int(input("Enter a number: "))

if n == 1 or n == 0:
    print("Not Prime")
else:
    prime = 0
    for i in range(2, n):
        if n % i == 0:
            prime = 1
    if prime == 1:
        print("It is not prime")
    else:
        print("It is prime")
