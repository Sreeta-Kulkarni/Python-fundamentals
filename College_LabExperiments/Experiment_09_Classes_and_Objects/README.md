# Experiment 9: Classes and Objects

## Aim
To understand and implement the concept of Object-Oriented Programming
(OOP) in Python. Programs include creating a `Student` class with a
constructor and objects, implementing methods to display details, calculate
percentage, and determine pass/fail results, finding the class average, and
demonstrating single, multiple, multilevel, and hybrid inheritance along
with method overriding.

## Theory
A **class** is a blueprint for creating objects; an **object** is an
instance of a class. Classes contain **attributes** (variables) and
**methods** (functions). The `__init__` constructor is called automatically
when an object is created, and is used to initialize the class's
attributes.

**Inheritance** allows one class (child) to inherit methods and properties
from another class (parent class), promoting code reusability and reducing
redundancy. Python supports several types:
- **Single** — one child inherits from one parent.
- **Multiple** — one child inherits from more than one parent.
- **Multilevel** — a chain of inheritance (grandparent → parent → child).
- **Hybrid** — a combination of the above (e.g. diamond-shaped inheritance).

**Method overriding** occurs when a child class provides a different
implementation of a method already defined in the parent class.

## Programs

| # | Program | File |
|---|---------|------|
| 1 | `Student` class: constructor + display for n students | `program_01_student_class_basic.py` |
| 2 | `Student` class with percentage, pass/fail, and class average | `program_02_student_class_with_result.py` |
| 3 | Single, multiple, and multilevel inheritance demos | `program_03_inheritance_types.py` |
| 4 | Method overriding (one parent, two children) | `program_04_method_overriding.py` |
| 5 | Hybrid (diamond) inheritance demo | `program_05_hybrid_inheritance.py` |

## Sample Output

```
Student Details:
Name: Rakesh
SAP ID: 50002
Physics: 70
Chemistry: 80
Maths: 90
Percentage: 80.0
Result: Pass
```

```
Class A
Class B
Class C
Class D
```

## Learning Outcomes
- Create classes and objects to represent real-world entities.
- Use constructors to initialize object attributes.
- Implement methods to calculate percentage and pass/fail results.
- Understand and implement single, multiple, multilevel, and hybrid
  inheritance.
- Implement method overriding to modify inherited behavior.
