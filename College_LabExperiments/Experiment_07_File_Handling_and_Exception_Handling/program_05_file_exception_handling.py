try:
    file = open("sample.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("Error: File not found")
except PermissionError:
    print("Permission denied")
except IOError:
    print("Error: Input/output error.")
