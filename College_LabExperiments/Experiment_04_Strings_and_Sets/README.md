# Experiment 4: Strings and Sets

## Aim
To understand and implement string and set operations in Python: counting
capital letters, vowels, substring occurrences, and alphabet frequency in a
string; printing words of a sentence separately; finding unique words using
sets; and performing set operations like union, intersection, and
difference.

## Theory
A **string** is a sequence of characters. Python provides built-in methods
such as `len()`, `count()`, `lower()`, `upper()`, and `split()` to work with
strings. Loops let us traverse each character to count vowels, capitals, or
substring occurrences (traversal left to right).

A **set** is an unordered collection of unique elements in `{ }`. Sets
automatically remove duplicates, making them useful for finding unique words.
Key set operations:
- **Union (`|`)** — combines elements from both sets
- **Intersection (`&`)** — finds common elements
- **Difference (`-`)** — elements in one set but not the other

## Programs

| # | Program | File |
|---|---------|------|
| 1 | Count capital letters in a string | `program_01_count_capital_letters.py` |
| 2 | Count total vowels in a string | `program_02_count_vowels.py` |
| 3 | Print words of a sentence on separate lines | `program_03_print_words_in_lines.py` |
| 4 | Count occurrences of a substring | `program_04_count_substring_occurrences.py` |
| 5 | Count frequency of each alphabet (case-insensitive) | `program_05_count_alphabet_frequency.py` |
| 6 | Count unique words in a sentence using sets | `program_06_count_unique_words.py` |
| 7 | Common/unique fruits between two user-input sets | `program_07_fruit_sets.py` |
| 8 | Union, intersection, difference on two sets | `program_08_set_operations.py` |

## Sample Output

```
Enter a string: Hello, I am Sreeta
Number of capital letters:  3
```

```
Union: {'pomegranate', 'apple', 'banana', 'guava', 'pineapple', 'cherry'}
Intersection: {'banana', 'cherry'}
Difference S1-S2: {'pineapple', 'apple'}
```

## Learning Outcomes
- Apply string traversal using loops to process each character.
- Count uppercase letters and vowels using conditional statements.
- Find substring occurrences using left-to-right traversal.
- Split a sentence into words and identify unique words using sets.
- Perform union, intersection, and difference on sets.
