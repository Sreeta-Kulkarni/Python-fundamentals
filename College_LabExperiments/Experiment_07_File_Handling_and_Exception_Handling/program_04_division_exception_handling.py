n = int(input("Enter number of test cases: "))

for i in range(n):
    try:
        a, b = map(int, input(f"Enter values for test case {i + 1} (a b): ").split())
        print(a // b)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except ValueError:
        print("Error: Invalid input. Please enter integers only.")
