# Experiment 6: Functions, Recursion, and Lambda

## Aim
To understand and implement Python functions, recursion, and lambda
functions. Programs include finding the maximum and minimum values from a
sequence without built-in functions, calculating the sum of cubes of
positive integers, printing numbers and the Fibonacci series using
recursion, and using lambda functions to compute the volume of a cone and
the max/min from a list. The experiment also demonstrates keyword, default,
and variable-length function arguments, and dictionary operations using
lambda.

## Theory
A **function** (`def`) is a reusable block of code that performs a specific
task, taking parameters and returning results via `return`. **Recursion** is
when a function calls itself to solve a problem broken into smaller
subproblems, requiring a base case to stop. A **lambda function** is a small
anonymous function defined with the `lambda` keyword — useful for short,
single-expression operations. Python functions also support **keyword
arguments** (passed by name), **default arguments** (fallback value if none
given), and **variable-length arguments** (`*args`).

## Programs

| # | Program | File |
|---|---------|------|
| 1 | Max and min from a sequence (no built-ins) | `program_01_max_min_from_sequence.py` |
| 2 | Sum of cubes of positive integers < n | `program_02_sum_of_cubes.py` |
| 3 | Print 1 to n using recursion | `program_03_print_1_to_n_recursion.py` |
| 4 | Fibonacci series using recursion | `program_04_fibonacci_recursion.py` |
| 5 | Lambda function — volume of a cone | `program_05_lambda_volume_of_cone.py` |
| 6 | Lambda function — max/min tuple from a list | `program_06_lambda_max_min_tuple.py` |
| 7 | Keyword, default, and variable-length arguments | `program_07_function_arguments.py` |
| 8 | Check if all dictionary values are the same (lambda) | `program_08_dict_values_same_lambda.py` |
| 9 | Build a dictionary from two separate lists | `program_09_dictionary_from_two_lists.py` |

## Sample Output

```
Enter number of terms: 7
0 1 1 2 3 5 8
```

```
Enter radius: 7
Enter height: 5
Volume of Cone = 256.4333333333333
```

## Learning Outcomes
- Write user-defined functions to perform specific tasks.
- Understand and implement recursion, including base cases.
- Implement lambda (anonymous) functions for simple calculations.
- Differentiate between keyword, default, and variable-length arguments.
- Combine lambda functions with dictionaries to check conditions on data.
