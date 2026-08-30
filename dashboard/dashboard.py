import tkinter as tk
from tkinter import messagebox


def open_pdf():
    messagebox.showinfo(
        "PDF Study",
        "PDF Upload module will be available soon."
    )


def open_notes():
    messagebox.showinfo(
        "Notes",
        "Notes module will be available soon."
    )


def open_quiz():
    messagebox.showinfo(
        "Quiz",
        "Quiz module will be available soon."
    )


def open_progress():
    messagebox.showinfo(
        "Progress",
        "Progress module will be available soon."
    )


def logout():
    result = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if result:
        root.destroy()


# Main Window
root = tk.Tk()
root.title("AI Study Assistant - Dashboard")
root.geometry("900x600")
root.resizable(False, False)


# Header
header = tk.Frame(root)
header.pack(fill="x", padx=30, pady=25)

title = tk.Label(
    header,
    text="AI Study Assistant",
    font=("Arial", 25, "bold")
)
title.pack(side="left")

logout_button = tk.Button(
    header,
    text="Logout",
    font=("Arial", 10, "bold"),
    command=logout
)
logout_button.pack(side="right")


# Welcome
welcome = tk.Label(
    root,
    text="Welcome to your Study Dashboard!",
    font=("Arial", 20, "bold")
)
welcome.pack(pady=(30, 10))

description = tk.Label(
    root,
    text="Choose a feature to continue your learning.",
    font=("Arial", 11)
)
description.pack(pady=(0, 35))


# Features
features_frame = tk.Frame(root)
features_frame.pack()


pdf_button = tk.Button(
    features_frame,
    text="📄\nPDF Study",
    font=("Arial", 14, "bold"),
    width=18,
    height=5,
    command=open_pdf
)
pdf_button.grid(row=0, column=0, padx=15, pady=15)


notes_button = tk.Button(
    features_frame,
    text="📝\nNotes",
    font=("Arial", 14, "bold"),
    width=18,
    height=5,
    command=open_notes
)
notes_button.grid(row=0, column=1, padx=15, pady=15)


quiz_button = tk.Button(
    features_frame,
    text="🧠\nQuiz",
    font=("Arial", 14, "bold"),
    width=18,
    height=5,
    command=open_quiz
)
quiz_button.grid(row=1, column=0, padx=15, pady=15)


progress_button = tk.Button(
    features_frame,
    text="📊\nProgress",
    font=("Arial", 14, "bold"),
    width=18,
    height=5,
    command=open_progress
)
progress_button.grid(row=1, column=1, padx=15, pady=15)


# Footer
footer = tk.Label(
    root,
    text="AI Study Assistant | Personalized Learning",
    font=("Arial", 9)
)
footer.pack(side="bottom", pady=20)


root.mainloop()