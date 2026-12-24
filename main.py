
import tkinter as tk
from tkinter import messagebox

# Employee Payroll Management System

def open_employees():
    messagebox.showinfo("Employees", "Employee Management")

def open_payroll():
    messagebox.showinfo("Payroll", "Payroll Management")

def exit_system():
    root.destroy()


# Main Window
root = tk.Tk()
root.title("Employee Payroll Management System")
root.geometry("700x500")
root.configure(bg="#f0f2f5")

# Heading
heading = tk.Label(
    root,
    text="Employee Payroll Management System",
    font=("Arial", 20, "bold"),
    bg="#f0f2f5",
    fg="#1a237e"
)
heading.pack(pady=30)

# Welcome Message
welcome = tk.Label(
    root,
    text="Welcome to the Payroll Management System",
    font=("Arial", 13),
    bg="#f0f2f5"
)
welcome.pack(pady=10)

# Buttons
tk.Button(
    root,
    text="Employee Management",
    width=25,
    command=open_employees
).pack(pady=10)

tk.Button(
    root,
    text="Payroll Management",
    width=25,
    command=open_payroll
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    width=25,
    command=exit_system
).pack(pady=10)

root.mainloop()
