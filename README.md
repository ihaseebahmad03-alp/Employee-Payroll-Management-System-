
import tkinter as tk
from tkinter import messagebox
from dashboard import open_dashboard


ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


def open_login(root):

    root.title("Admin Login")
    root.geometry("450x400")
    root.configure(bg="#f0f2f5")

    tk.Label(
        root,
        text="EMPLOYEE PAYROLL SYSTEM",
        font=("Arial", 18, "bold"),
        bg="#f0f2f5",
        fg="#1a237e"
    ).pack(pady=35)

    tk.Label(
        root,
        text="Administrator Login",
        font=("Arial", 14),
        bg="#f0f2f5"
    ).pack(pady=10)

    tk.Label(root, text="Username", bg="#f0f2f5").pack()

    username = tk.Entry(root, width=30)
    username.pack(pady=8)

    tk.Label(root, text="Password", bg="#f0f2f5").pack()

    password = tk.Entry(root, width=30, show="*")
    password.pack(pady=8)

    def login():

        if (username.get() == ADMIN_USERNAME
                and password.get() == ADMIN_PASSWORD):

            messagebox.showinfo(
                "Success",
                "Welcome Administrator!"
            )

            open_dashboard(root)

        else:
            messagebox.showerror(
                "Login Failed",
                "Incorrect username or password"
            )

    tk.Button(
        root,
        text="Login",
        command=login,
        width=20
    ).pack(pady=25)


