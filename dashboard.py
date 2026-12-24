
import tkinter as tk
from employees import open_employee_window
from payroll import open_payroll_window
from salary_slip import open_salary_slip_window


def open_dashboard(root):

    root.title("Employee Payroll Management System")
    root.geometry("750x550")
    root.configure(bg="#f0f2f5")

    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(
        root,
        text="EMPLOYEE PAYROLL SYSTEM",
        font=("Arial", 22, "bold"),
        bg="#f0f2f5",
        fg="#1a237e"
    ).pack(pady=30)

    tk.Label(
        root,
        text="Administrator Dashboard",
        font=("Arial", 15),
        bg="#f0f2f5"
    ).pack(pady=10)

    buttons = [
        ("Employee Management", open_employee_window),
        ("Payroll Management", open_payroll_window),
        ("Salary Slips", open_salary_slip_window)
    ]

    for title, action in buttons:
        tk.Button(
            root,
            text=title,
            command=action,
            width=30,
            height=2,
            font=("Arial", 12)
        ).pack(pady=12)

    tk.Button(
        root,
        text="Exit Application",
        command=root.destroy,
        width=30,
        height=2
    ).pack(pady=20)
