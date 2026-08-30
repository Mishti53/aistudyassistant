import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib
import sys
import os


DATABASE_NAME = "study_assistant.db"


# ---------------- PASSWORD HASH ----------------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ---------------- LOGIN FUNCTION ----------------

def login_user():

    email = email_entry.get().strip()
    password = password_entry.get()

    # Check empty fields
    if not email or not password:
        messagebox.showwarning(
            "Missing Information",
            "Please enter email and password."
        )
        return

    # Hash entered password
    hashed_password = hash_password(password)

    try:

        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT id, name, email
            FROM users
            WHERE email = ? AND password = ?
            """,
            (email, hashed_password)
        )

        user = cursor.fetchone()

        connection.close()

        # Login successful
        if user:

            user_id = user[0]
            user_name = user[1]

            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {user_name}!"
            )
            root.destroy()
            dashboard_path=os.path.join(
                os.path.dirname(os.path.dirname(__file__)),
                "dashboard",
                "dashboard.py"
                )
            os.system(f'python "{dashboard_path}"')

            
        # Login failed
        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid email or password."
            )

    except sqlite3.Error as error:

        messagebox.showerror(
            "Database Error",
            f"Something went wrong:\n{error}"
        )


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()

root.title("AI Study Assistant - Login")

root.geometry("500x550")

root.resizable(False, False)


# ---------------- TITLE ----------------

title_label = tk.Label(
    root,
    text="AI Study Assistant",
    font=("Arial", 26, "bold")
)

title_label.pack(pady=(60, 10))


subtitle_label = tk.Label(
    root,
    text="Login to continue your learning journey",
    font=("Arial", 11)
)

subtitle_label.pack(pady=(0, 40))


# ---------------- EMAIL ----------------

email_label = tk.Label(
    root,
    text="Email",
    font=("Arial", 11, "bold")
)

email_label.pack(anchor="w", padx=80)


email_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35
)

email_entry.pack(pady=(5, 20))


# ---------------- PASSWORD ----------------

password_label = tk.Label(
    root,
    text="Password",
    font=("Arial", 11, "bold")
)

password_label.pack(anchor="w", padx=80)


password_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35,
    show="*"
)

password_entry.pack(pady=(5, 30))


# ---------------- LOGIN BUTTON ----------------

login_button = tk.Button(
    root,
    text="Login",
    font=("Arial", 12, "bold"),
    width=25,
    command=login_user
)

login_button.pack(pady=10)


# ---------------- REGISTER TEXT ----------------

register_label = tk.Label(
    root,
    text="Don't have an account? Register first.",
    font=("Arial", 10)
)

register_label.pack(pady=20)


# ---------------- FOOTER ----------------

footer_label = tk.Label(
    root,
    text="AI Study Assistant",
    font=("Arial", 9)
)

footer_label.pack(side="bottom", pady=20)


# ---------------- START APPLICATION ----------------

root.mainloop()