# Experiment 8: GUI and Backend Connectivity

## Aim
To understand the basics of GUI programming in Python using Tkinter, and to
connect Python applications with SQLite databases. Programs include a basic
calculator GUI, a student registration system with database integration, a
task manager application (add/edit/delete), and a login/signup
authentication system with password hashing.

## Theory
**Tkinter** is Python's standard GUI toolkit, providing widgets such as
buttons, labels, entry fields, and listboxes, and customizable windows with
titles and fixed sizes. User interactions are handled through event-driven
programming (e.g. `command=` callbacks on buttons).

**SQLite** (via the `sqlite3` module) is a lightweight, file-based database
used to store, retrieve, and manage data using SQL queries — useful for
persisting registrations, tasks, or user accounts from a GUI application.
Passwords should never be stored in plain text; `hashlib.sha256` is used
here to hash passwords before storing them.

## Programs

| # | Program | File |
|---|---------|------|
| 1 | Basic calculator GUI (add/subtract/multiply/divide) | `program_01_simple_calculator_gui.py` |
| 2 | Student registration form with SQLite storage | `program_02_student_registration_gui.py` |
| 3 | Task manager GUI (add/edit/delete via SQLite + Listbox) | `program_03_task_manager_gui.py` |
| 4 | Login & signup system with hashed passwords (SQLite) | `program_04_login_signup_gui.py` |

## Running these programs
These are desktop GUI apps and need a display to run (they call
`root.mainloop()`), so they won't run in a headless terminal or notebook —
run them locally with `python program_01_simple_calculator_gui.py` etc. Each
program that uses SQLite will create its own `.db` file (e.g. `students.db`,
`tasks.db`, `users.db`) in the working directory the first time it runs.

## Learning Outcomes
- Create and customize GUI windows with Tkinter widgets.
- Handle user interactions through event-driven programming.
- Connect Python applications to SQLite databases.
- Implement a task manager (add, edit, delete) backed by a database.
- Design a login/signup system with input validation and password hashing.
