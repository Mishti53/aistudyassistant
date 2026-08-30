import tkinter as tk


def main():
    root = tk.Tk()

    root.title("AI Study Assistant")
    root.geometry("1000x650")
    root.minsize(800, 500)

    title = tk.Label(
        root,
        text="AI Study Assistant",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=100)

    subtitle = tk.Label(
        root,
        text="Personalized Learning & Quiz System",
        font=("Arial", 14)
    )
    subtitle.pack()

    root.mainloop()


if __name__ == "__main__":
    main()