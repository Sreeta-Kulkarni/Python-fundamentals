check = lambda x: len(set(x.values())) == 1

d1 = {"a": 5, "b": 5, "c": 5}
if check(d1):
    print("All values are same")
else:
    print("Values are not the same")

d2 = {"a": 3, "b": 3, "c": 11}
if check(d2):
    print("All values are same")
else:
    print("Values are not the same")
