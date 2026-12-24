
import tkinter as tk
from tkinter import messagebox


ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


def open_login():

    window = tk.Tk()
    window.title("Admin Login")
    window.geometry("400x350")
    window.configure(bg="#f0f2f5")

    tk.Label(
        window,
        text="Employee Payroll System",
        font=("Arial", 17, "bold"),
        bg="#f0f2f5"
    ).pack(pady=25)

    tk.Label(window, text="Username").pack()

    username = tk.Entry(window, width=30)
    username.pack(pady=8)

    tk.Label(window, text="Password").pack()

    password = tk.Entry(window, width=30, show="*")
    password.pack(pady=8)

    def login():

        if (username.get() == ADMIN_USERNAME
                and password.get() == ADMIN_PASSWORD):

            messagebox.showinfo(
                "Login Successful",
                "Welcome, Administrator!"
            )

            window.destroy()

        else:
            messagebox.showerror(
                "Login Failed",
                "Incorrect username or password"
            )

    tk.Button(
        window,
        text="Login",
        command=login,
        width=20
    ).pack(pady=20)

    window.mainloop()
