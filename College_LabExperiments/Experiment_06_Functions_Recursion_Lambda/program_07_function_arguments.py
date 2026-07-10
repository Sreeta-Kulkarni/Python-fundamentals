# a. Keyword argument
def student(name, age):
    print(name, age)


student(age=19, name="Sreeta")


# b. Default argument
def greet(name="Guest"):
    print("Hello", name)


greet()
greet("chaitanya")


# c. Variable-length argument
def total(*numbers):
    print(sum(numbers))


total(10, 20, 30)
