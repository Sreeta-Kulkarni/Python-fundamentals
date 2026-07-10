import tkinter as tk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    course TEXT,
    phone TEXT
)
""")
conn.commit()


def register_student():
    name = entry_name.get()
    email = entry_email.get()
    course = entry_course.get()
    phone = entry_phone.get()

    if name == "" or email == "" or course == "" or phone == "":
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    cursor.execute(
        "INSERT INTO students (name, email, course, phone) VALUES (?, ?, ?, ?)",
        (name, email, course, phone)
    )
    conn.commit()
    messagebox.showinfo("Success", "Student Registered Successfully")

    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_course.delete(0, tk.END)
    entry_phone.delete(0, tk.END)


window = tk.Tk()
window.title("Student Registration")
window.geometry("400x350")
window.resizable(False, False)

tk.Label(window, text="Student Registration Form", font=("Arial", 14)).pack(pady=10)

tk.Label(window, text="Name").pack()
entry_name = tk.Entry(window, width=30)
entry_name.pack()

tk.Label(window, text="Email").pack()
entry_email = tk.Entry(window, width=30)
entry_email.pack()

tk.Label(window, text="Course").pack()
entry_course = tk.Entry(window, width=30)
entry_course.pack()

tk.Label(window, text="Phone").pack()
entry_phone = tk.Entry(window, width=30)
entry_phone.pack()

tk.Button(window, text="Register", command=register_student).pack(pady=15)

window.mainloop()
