import tkinter as tk
from tkinter import messagebox, ttk

from password_checker import check_password
from password_generator import generate_password
from database import password_exists, save_password


def analyze_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Please enter password"
        )
        return

    result = check_password(password)

    text = "\n".join(result["report"])
    text += f"\n\nScore : {result['score']}/100"
    text += f"\nStrength : {result['strength']}"

    if password_exists(password):
        text += "\n\nPassword already used"
    else:
        save_password(password)
        text += "\n\nPassword is unique"

    if result["strength"] != "STRONG":
        text += "\n\nSuggested Password:\n"
        text += generate_password()

    result_label.config(text=text)

    progress["value"] = result["score"]


def show_password():

    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


root = tk.Tk()

root.title("Password Strength Analyzer")
root.geometry("600x500")


title = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial",18,"bold")
)

title.pack(pady=15)


tk.Label(
    root,
    text="Enter Password"
).pack()


password_entry = tk.Entry(
    root,
    width=35,
    show="*"
)

password_entry.pack(pady=10)


show_var = tk.BooleanVar()


tk.Checkbutton(
    root,
    text="Show Password",
    variable=show_var,
    command=show_password
).pack()


tk.Button(
    root,
    text="Check Strength",
    command=analyze_password
).pack(pady=15)


progress = ttk.Progressbar(
    root,
    length=300,
    maximum=100
)

progress.pack()


result_label = tk.Label(
    root,
    text="",
    justify="left"
)

result_label.pack(pady=20)


root.mainloop()