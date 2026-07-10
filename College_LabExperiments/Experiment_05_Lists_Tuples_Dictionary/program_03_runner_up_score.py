n = int(input("Enter number of students: "))
scores = list(map(int, input("Enter scores: ").split()))
scores = list(set(scores))
scores.sort()

print("Runner up score:", scores[-2])
