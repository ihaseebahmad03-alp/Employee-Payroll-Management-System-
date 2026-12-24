
import tkinter as tk
from tkinter import messagebox
from database import connect_db


def open_salary_slip_window():

    window = tk.Toplevel()
    window.title("Employee Salary Slips")
    window.geometry("600x500")

    tk.Label(
        window,
        text="Salary Slip Management",
        font=("Arial", 18, "bold")
    ).pack(pady=20)

    records = []

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT payroll.payroll_id,
               employees.name,
               payroll.month,
               payroll.basic_salary,
               payroll.allowances,
               payroll.deductions,
               payroll.net_salary
        FROM payroll
        JOIN employees
        ON payroll.employee_id = employees.employee_id
        ORDER BY payroll.payroll_id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    slip_list = tk.Listbox(window, width=65, height=12)
    slip_list.pack(pady=15)

    for record in records:
        slip_list.insert(
            tk.END,
            f"Slip #{record[0]} | {record[1]} | {record[2]}"
        )

    def show_slip():

        selection = slip_list.curselection()

        if not selection:
            messagebox.showwarning(
                "Selection",
                "Please select a salary slip"
            )
            return

        record = records[selection[0]]

        details = (
            f"EMPLOYEE SALARY SLIP\n\n"
            f"Slip ID: {record[0]}\n"
            f"Employee: {record[1]}\n"
            f"Month: {record[2]}\n\n"
            f"Basic Salary: Rs. {record[3]:.2f}\n"
            f"Allowances: Rs. {record[4]:.2f}\n"
            f"Deductions: Rs. {record[5]:.2f}\n"
            f"------------------------------\n"
            f"Net Salary: Rs. {record[6]:.2f}"
        )

        slip_window = tk.Toplevel(window)
        slip_window.title("Salary Slip")
        slip_window.geometry("450x400")

        tk.Label(
            slip_window,
            text=details,
            font=("Arial", 12),
            justify="left"
        ).pack(padx=20, pady=30)

    tk.Button(
        window,
        text="View Salary Slip",
        command=show_slip,
        width=22
    ).pack(pady=15)
