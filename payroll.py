
import tkinter as tk
from tkinter import messagebox
from database import connect_db, get_employees


def calculate_salary(basic, allowances, deductions):
    return basic + allowances - deductions


def open_payroll_window():

    window = tk.Toplevel()
    window.title("Payroll Management")
    window.geometry("600x500")

    tk.Label(
        window,
        text="Monthly Payroll Management",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    employees = get_employees()

    employee_names = [
        f"{emp[0]} - {emp[1]}" for emp in employees
    ]

    selected = tk.StringVar()

    tk.Label(window, text="Select Employee").pack()

  if employee_names:
    employee_menu = tk.OptionMenu(
        window,
        selected,
        employee_names[0],
        *employee_names[1:]
    )
else:
    selected.set("No employees available")
    employee_menu = tk.OptionMenu(
        window,
        selected,
        "No employees available"
    )

employee_menu.pack(pady=10)

    tk.Label(window, text="Payroll Month (e.g. December 2026)").pack()

    month_entry = tk.Entry(window, width=30)
    month_entry.pack(pady=10)

    def process_payroll():

        if not employees:
    messagebox.showerror(
        "Error",
        "Please add an employee first"
    )
    return

if not selected.get() or not month_entry.get().strip():
            messagebox.showerror(
                "Error", "Select employee and enter month"
            )
            return

        employee_id = int(selected.get().split(" - ")[0])

        employee = next(
            (emp for emp in employees if emp[0] == employee_id),
            None
        )

        if employee is None:
            return

        basic = employee[4]
        allowances = employee[5]
        deductions = employee[6]

        net_salary = calculate_salary(
            basic, allowances, deductions
        )

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO payroll
            (employee_id, month, basic_salary,
             allowances, deductions, net_salary)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            employee_id,
            month_entry.get().strip(),
            basic,
            allowances,
            deductions,
            net_salary
        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Payroll Successful",
            f"Net Salary: Rs. {net_salary:.2f}"
        )

    tk.Button(
        window,
        text="Process Payroll",
        command=process_payroll,
        width=22
    ).pack(pady=20)
