class Student:
    def __init__(self, name, sap_id, phy, chem, maths):
        self.name = name
        self.sap_id = sap_id
        self.phy = phy
        self.chem = chem
        self.maths = maths

    def display(self):
        print("\nStudent Details:")
        print("Name:", self.name)
        print("SAP ID:", self.sap_id)
        print("Physics:", self.phy)
        print("Chemistry:", self.chem)
        print("Maths:", self.maths)

    def marks_percentage(self):
        total = self.phy + self.chem + self.maths
        percentage = total / 3
        return percentage

    def display_result(self):
        if self.phy > 40 and self.chem > 40 and self.maths > 40:
            result = "Pass"
        else:
            result = "Fail"
        print("Result:", result)


def class_average(students):
    total_percentage = 0
    for s in students:
        total_percentage += s.marks_percentage()
    avg = total_percentage / len(students)
    return avg


n = int(input("Enter number of students: "))
students = []

for i in range(n):
    print(f"\nEnter details for Student {i + 1}:")
    name = input("Enter Name: ")
    sap_id = input("Enter SAP ID: ")
    phy = int(input("Enter Physics Marks: "))
    chem = int(input("Enter Chemistry Marks: "))
    maths = int(input("Enter Maths Marks: "))
    students.append(Student(name, sap_id, phy, chem, maths))

for s in students:
    s.display()
    print("Percentage:", s.marks_percentage())
    s.display_result()

print("\nClass Average Percentage:", class_average(students))
