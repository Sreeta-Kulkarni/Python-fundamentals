# --- Single inheritance ---
class Parent:
    def show_parent(self):
        print("This is Parent class")


class Child(Parent):
    def show_child(self):
        print("This is Child class")


obj = Child()
obj.show_parent()
obj.show_child()


# --- Multiple inheritance ---
class Father:
    def skills_father(self):
        print("Father: Gardening")


class Mother:
    def skills_mother(self):
        print("Mother: Cooking")


class Child2(Father, Mother):
    def skills_child(self):
        print("Child: Coding")


obj2 = Child2()
obj2.skills_father()
obj2.skills_mother()
obj2.skills_child()


# --- Multilevel inheritance ---
class Grandparent:
    def show_grandparent(self):
        print("Grandparent class")


class Parent2(Grandparent):
    def show_parent(self):
        print("Parent class")


class Child3(Parent2):
    def show_child(self):
        print("Child class")


obj3 = Child3()
obj3.show_grandparent()
obj3.show_parent()
obj3.show_child()
