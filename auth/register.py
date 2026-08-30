import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib


DATABASE_NAME = "study_assistant.db"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_user():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()
    confirm_password = confirm_entry.get()

    # Check empty fields
    if not name or not email or not password or not confirm_password:
        messagebox.showwarning(
            "Missing Information",
            "Please fill all fields."
        )
        return

    # Check password
    if password != confirm_password:
        messagebox.showerror(
            "Password Error",
            "Passwords do not match."
        )
        return

    # Basic email validation
    if "@" not in email or "." not in email:
        messagebox.showerror(
            "Invalid Email",
            "Please enter a valid email address."
        )
        return

    # Hash password
    hashed_password = hash_password(password)

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO users (name, email, password)
            VALUES (?, ?, ?)
            """,
            (name, email, hashed_password)
        )

        connection.commit()
        connection.close()

        messagebox.showinfo(
            "Registration Successful",
            "Account created successfully!"
        )

        # Clear fields
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        confirm_entry.delete(0, tk.END)

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Registration Error",
            "This email is already registered."
        )

    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            f"Something went wrong:\n{error}"
        )


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()

root.title("AI Study Assistant - Register")
root.geometry("500x600")
root.resizable(False, False)


# Heading
title_label = tk.Label(
    root,
    text="Create Your Account",
    font=("Arial", 24, "bold")
)
title_label.pack(pady=(40, 10))


subtitle_label = tk.Label(
    root,
    text="Start your personalized learning journey",
    font=("Arial", 11)
)
subtitle_label.pack(pady=(0, 30))


# Name
tk.Label(
    root,
    text="Full Name",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=70)

name_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35
)
name_entry.pack(pady=(5, 15))


# Email
tk.Label(
    root,
    text="Email",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=70)

email_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35
)
email_entry.pack(pady=(5, 15))


# Password
tk.Label(
    root,
    text="Password",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=70)

password_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35,
    show="*"
)
password_entry.pack(pady=(5, 15))


# Confirm Password
tk.Label(
    root,
    text="Confirm Password",
    font=("Arial", 11, "bold")
).pack(anchor="w", padx=70)

confirm_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35,
    show="*"
)
confirm_entry.pack(pady=(5, 25))


# Register Button
register_button = tk.Button(
    root,
    text="Create Account",
    font=("Arial", 12, "bold"),
    width=25,
    command=register_user
)
register_button.pack(pady=10)


# Footer
footer_label = tk.Label(
    root,
    text="AI Study Assistant",
    font=("Arial", 9)
)
footer_label.pack(side="bottom", pady=20)


root.mainloop()