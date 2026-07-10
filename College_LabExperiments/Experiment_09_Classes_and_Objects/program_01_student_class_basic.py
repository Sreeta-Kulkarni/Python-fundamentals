class Student:
    def __init__(self, name, sap_id, phy, chem, maths):
        self.name = name
        self.sap_id = sap_id
        self.marks = {
            "Physics": phy,
            "Chemistry": chem,
            "Maths": maths
        }

    def display(self):
        print("\nStudent Details:")
        print("Name:", self.name)
        print("SAP ID:", self.sap_id)
        print("Marks:")
        for subject, mark in self.marks.items():
            print(f"{subject}: {mark}")


n = int(input("Enter number of students: "))
students = []

for i in range(n):
    print(f"\nEnter details for Student {i + 1}:")
    name = input("Enter Name: ")
    sap_id = input("Enter SAP ID: ")
    phy = int(input("Enter Physics Marks: "))
    chem = int(input("Enter Chemistry Marks: "))
    maths = int(input("Enter Maths Marks: "))
    student = Student(name, sap_id, phy, chem, maths)
    students.append(student)

print("\n--- All Student Details ---")
for s in students:
    s.display()
