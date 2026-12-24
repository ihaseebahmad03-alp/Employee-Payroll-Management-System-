
import tkinter as tk
from tkinter import messagebox
from database import add_employee, get_employees


def open_employee_window():

    window = tk.Toplevel()
    window.title("Employee Management")
    window.geometry("650x550")

    tk.Label(
        window,
        text="Employee Management",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    fields = [
        "Name",
        "Department",
        "Designation",
        "Basic Salary",
        "Allowances",
        "Deductions"
    ]

    entries = {}

    for field in fields:
        tk.Label(window, text=field).pack()
        entry = tk.Entry(window, width=35)
        entry.pack(pady=4)
        entries[field] = entry

    def save_employee():

        try:
            name = entries["Name"].get().strip()
            department = entries["Department"].get().strip()
            designation = entries["Designation"].get().strip()

            basic_salary = float(entries["Basic Salary"].get())
            allowances = float(entries["Allowances"].get() or 0)
            deductions = float(entries["Deductions"].get() or 0)

            if not name:
                messagebox.showerror("Error", "Enter employee name")
                return

            if min(basic_salary, allowances, deductions) < 0:
                messagebox.showerror("Error", "Amounts cannot be negative")
                return

            add_employee(
                name, department, designation,
                basic_salary, allowances, deductions
            )

            messagebox.showinfo(
                "Success",
                "Employee added successfully!"
            )

            for entry in entries.values():
                entry.delete(0, tk.END)

            show_employees()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid salary amounts"
            )

    def show_employees():

        employee_list.delete(0, tk.END)

        for employee in get_employees():
            employee_list.insert(
                tk.END,
                f"ID: {employee[0]} | {employee[1]} | "
                f"{employee[2]} | Salary: {employee[4]}"
            )

    tk.Button(
        window,
        text="Save Employee",
        command=save_employee,
        width=20
    ).pack(pady=10)

    tk.Label(
        window,
        text="Employee Records",
        font=("Arial", 13, "bold")
    ).pack(pady=5)

    employee_list = tk.Listbox(window, width=75, height=8)
    employee_list.pack(pady=10)

    show_employees()
