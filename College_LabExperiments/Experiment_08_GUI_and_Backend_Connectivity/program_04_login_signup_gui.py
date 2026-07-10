import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")
conn.commit()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def signup():
    username = signup_user.get()
    password = signup_pass.get()

    if username == "" or password == "":
        messagebox.showwarning("Warning", "Fields cannot be empty")
        return

    hashed = hash_password(password)
    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed)
        )
        conn.commit()
        messagebox.showinfo("Success", "Account created!")
        signup_window.destroy()
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Username already exists")


def login():
    username = login_user.get()
    password = login_pass.get()
    hashed = hash_password(password)

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hashed)
    )
    user = cursor.fetchone()

    if user:
        messagebox.showinfo("Success", f"Welcome, {username}!")
    else:
        messagebox.showerror("Error", "Invalid username or password")


def open_signup_window():
    global signup_window, signup_user, signup_pass
    signup_window = tk.Toplevel(root)
    signup_window.title("Sign Up")
    signup_window.geometry("300x200")

    tk.Label(signup_window, text="Username").pack(pady=5)
    signup_user = tk.Entry(signup_window)
    signup_user.pack()

    tk.Label(signup_window, text="Password").pack(pady=5)
    signup_pass = tk.Entry(signup_window, show="*")
    signup_pass.pack()

    tk.Button(signup_window, text="Create Account", command=signup).pack(pady=10)


root = tk.Tk()
root.title("Login System")
root.geometry("300x250")

tk.Label(root, text="Login", font=("Arial", 14)).pack(pady=10)

tk.Label(root, text="Username").pack()
login_user = tk.Entry(root)
login_user.pack()

tk.Label(root, text="Password").pack()
login_pass = tk.Entry(root, show="*")
login_pass.pack()

tk.Button(root, text="Login", command=login).pack(pady=10)
tk.Button(root, text="Sign Up", command=open_signup_window).pack()

root.mainloop()
