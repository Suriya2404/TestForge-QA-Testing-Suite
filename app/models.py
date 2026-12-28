
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "database" / "testforge.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                department TEXT NOT NULL,
                salary REAL NOT NULL CHECK(salary > 0)
            )
        """)


def get_all_employees():
    with get_connection() as connection:
        employees = connection.execute(
            "SELECT * FROM employees ORDER BY id DESC"
        ).fetchall()

    return [dict(employee) for employee in employees]


def add_employee(name, email, department, salary):
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO employees (name, email, department, salary)
            VALUES (?, ?, ?, ?)
        """, (name, email, department, salary))

        return cursor.lastrowid


def get_employee(employee_id):
    with get_connection() as connection:
        employee = connection.execute(
            "SELECT * FROM employees WHERE id = ?",
            (employee_id,)
        ).fetchone()

    return dict(employee) if employee else None


def update_employee(employee_id, name, email, department, salary):
    with get_connection() as connection:
        cursor = connection.execute("""
            UPDATE employees
            SET name = ?, email = ?, department = ?, salary = ?
            WHERE id = ?
        """, (name, email, department, salary, employee_id))

        return cursor.rowcount > 0


def delete_employee(employee_id):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM employees WHERE id = ?",
            (employee_id,)
        )

        return cursor.rowcount > 0
