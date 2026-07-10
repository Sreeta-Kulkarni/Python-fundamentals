# Experiment 5: Lists, Tuples, Dictionary

## Aim
To understand and implement different data structures in Python — lists,
tuples, and dictionaries. Programs include counting the frequency of values
in a range, storing numeric values in a tuple and calculating their average,
finding the runner-up score from a list of student scores, and creating
dictionaries to store and display information about persons and movies. The
experiment also covers building a contact book using dictionaries and a
to-do list manager using lists.

## Theory
- A **list** is an ordered, mutable collection (`[ ]`) that allows duplicate
  values — useful for a collection of items such as scores or tasks.
- A **tuple** is an ordered, immutable collection (`( )`) — useful when
  stored data should remain constant, e.g. calculating an average.
- A **dictionary** is a collection of key-value pairs (`{ }`) — useful for
  structured data such as names with cities, or contact/movie details.
  Methods like `keys()`, `values()`, and `items()` allow iteration over a
  dictionary's contents.

## Programs

| # | Program | File |
|---|---------|------|
| 1 | Count frequency of values in range 0-3 | `program_01_count_value_frequency.py` |
| 2 | Store n numeric values in a tuple, find average | `program_02_tuple_average.py` |
| 3 | Find the runner-up score from a list of scores | `program_03_runner_up_score.py` |
| 4 | Store & display student-city info using a dictionary | `program_04_student_city_dictionary.py` |
| 5 | Store & query movie details using a nested dictionary | `program_05_movie_dictionary.py` |
| 6 | Contact book (add/search/update/delete/display) | `program_06_contact_book.py` |
| 7 | To-do list manager (add/view/remove) | `program_07_todo_list_manager.py` |

## Sample Output

```
Enter number of students: 5
Enter scores: 2 9 6 4 5
Runner up score: 6
```

```
Number of Students in Each City:
Mumbai : 1
Bangalore : 1
Dehradun : 1
Ghaziabad : 1
```

## Learning Outcomes
- Understand and use lists, tuples, and dictionaries in Python.
- Store and process numeric values using tuples and calculate statistics.
- Use lists to store multiple values and find the runner-up score.
- Create dictionaries with key-value pairs for storing structured data.
- Build practical applications (contact book, to-do list) that add, view,
  update, and delete data.
