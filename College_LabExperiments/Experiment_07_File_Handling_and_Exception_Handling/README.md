# Experiment 7: File Handling and Exception Handling

## Aim
To understand and implement file handling and exception handling concepts in
Python. Tasks involve creating and working with text files to store and
process data (names, numbers, city details), performing operations like
counting entries, identifying patterns, finding maximum values, calculating
averages, and filtering data. The experiment also covers handling errors
using built-in exceptions (division by zero, invalid input) and user-defined
exception handling for file operations, plus a program execution counter.

## Theory
**File handling** lets data be stored permanently and accessed later.
Python's `open()` function supports modes: `r` (read), `w` (write,
overwrites), and `a` (append). Data such as names and numbers can be stored
line by line and processed with loops and conditions.

**Exception handling** manages runtime errors using `try`, `except`, `else`,
and `finally` blocks, preventing program crashes. Common exceptions include
`ZeroDivisionError` and `ValueError`. A program execution counter can be
implemented using file handling, where a file stores and updates the number
of times a program has been run.

## Programs

| # | Program | File |
|---|---------|------|
| 1 | Count names, vowel-starting names, longest name from `name.txt` | `program_01_names_file.py` |
| 2 | Max, average, and count > 100 from `numbers.txt` | `program_02_numbers_file.py` |
| 3 | Read & analyze city details from `city.txt` | `program_03_city_file.py` |
| 4 | Handle `ZeroDivisionError` / `ValueError` in division | `program_04_division_exception_handling.py` |
| 5 | Handle file exceptions (`FileNotFoundError`, etc.) | `program_05_file_exception_handling.py` |
| 6 | Program execution counter using a file | `program_06_execution_counter.py` |

Sample data files (`name.txt`, `numbers.txt`, `city.txt`) are included so the
programs run out of the box.

## Sample Output

```
Number of names:  7
Number of names starting with a vowel:  0
Longest name:  Chaitanya
```

```
Enter number of test cases: 3
Enter values for test case 1 (a b): 10 2
5
Enter values for test case 2 (a b): 5 0
Error: Division by zero is not allowed.
Enter values for test case 3 (a b): b 6
Error: Invalid input. Please enter integers only.
```

## Learning Outcomes
- Read from and write to text files using different file modes.
- Process structured file data (splitting lines, filtering by condition).
- Handle runtime errors gracefully using `try`/`except`.
- Build a program execution counter using persistent file storage.
