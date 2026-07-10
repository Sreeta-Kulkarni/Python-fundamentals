import tkinter as tk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL
)
""")
conn.commit()


def refresh_list():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM tasks")
    for row in cursor.fetchall():
        listbox.insert(tk.END, f"{row[0]}. {row[1]}")


def add_task():
    task = entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Task cannot be empty")
        return
    cursor.execute("INSERT INTO tasks (title) VALUES (?)", (task,))
    conn.commit()
    entry.delete(0, tk.END)
    refresh_list()


def delete_task():
    try:
        selected = listbox.get(listbox.curselection())
        task_id = int(selected.split(".")[0])
        cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        conn.commit()
        refresh_list()
    except Exception:
        messagebox.showerror("Error", "Please select a task to delete")


def edit_task():
    try:
        selected = listbox.get(listbox.curselection())
        task_id = int(selected.split(".")[0])
        new_task = entry.get()
        if new_task == "":
            messagebox.showwarning("Warning", "New task cannot be empty")
            return
        cursor.execute("UPDATE tasks SET title=? WHERE id=?", (new_task, task_id))
        conn.commit()
        entry.delete(0, tk.END)
        refresh_list()
    except Exception:
        messagebox.showerror("Error", "Select a task and enter new text")


root = tk.Tk()
root.title("Task Manager")
root.geometry("400x400")

entry = tk.Entry(root, width=30)
entry.pack(pady=10)

add_btn = tk.Button(root, text="Add Task", width=15, command=add_task)
add_btn.pack(pady=5)

edit_btn = tk.Button(root, text="Edit Task", width=15, command=edit_task)
edit_btn.pack(pady=5)

delete_btn = tk.Button(root, text="Delete Task", width=15, command=delete_task)
delete_btn.pack(pady=5)

listbox = tk.Listbox(root, width=40)
listbox.pack(pady=20)

refresh_list()
root.mainloop()
