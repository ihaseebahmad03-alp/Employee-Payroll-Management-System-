
import sqlite3

DATABASE_NAME = "payroll.db"


def connect_db():
    return sqlite3.connect(DATABASE_NAME)


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT,
            designation TEXT,
            basic_salary REAL NOT NULL,
            allowances REAL DEFAULT 0,
            deductions REAL DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payroll (
            payroll_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER,
            month TEXT,
            basic_salary REAL,
            allowances REAL,
            deductions REAL,
            net_salary REAL,
            FOREIGN KEY (employee_id)
            REFERENCES employees(employee_id)
        )
    """)

    conn.commit()
    conn.close()


def add_employee(name, department, designation,
                 basic_salary, allowances, deductions):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO employees
        (name, department, designation,
         basic_salary, allowances, deductions)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, department, designation,
          basic_salary, allowances, deductions))

    conn.commit()
    conn.close()


def get_employees():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    conn.close()
    return employees
