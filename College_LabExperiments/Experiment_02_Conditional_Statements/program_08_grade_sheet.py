name = input("Enter name: ")
roll = input("Enter Roll Number: ")
sapid = input("Enter sap ID: ")
sem = input("Enter semester: ")
course = input("Enter Course: ")

pds = int(input("Enter PDS marks: "))
python = int(input("Enter Python marks: "))
chemistry = int(input("Enter Chemistry marks: "))
english = int(input("Enter English marks: "))
physics = int(input("Enter Physics marks: "))

total = pds + python + chemistry + english + physics
percentage = total / 5
cgpa = percentage / 10

if cgpa <= 3.4:
    grade = "F"
elif cgpa <= 5.0:
    grade = "C"
elif cgpa <= 6.0:
    grade = "B"
elif cgpa <= 7.0:
    grade = "B+"
elif cgpa <= 8.0:
    grade = "A"
elif cgpa <= 9.0:
    grade = "A+"
else:
    grade = "O (Outstanding)"

print("\n----- Grade Sheet -----")
print("Name:", name)
print("Roll Number:", roll, " SAP ID:", sapid)
print("Sem:", sem, " Course:", course)
print("\nSubject Name : Marks")
print("PDS:", pds)
print("Python:", python)
print("Chemistry:", chemistry)
print("English:", english)
print("Physics:", physics)
print("\nTotal Marks:", total)
print("Percentage:", percentage, "%")
print("CGPA:", cgpa)
print("Grade:", grade)
