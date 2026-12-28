
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import (
    get_all_employees,
    add_employee,
    get_employee,
    update_employee,
    delete_employee
)

main = Blueprint("main", __name__)


@main.route("/")
def index():
    search = request.args.get("search", "").strip()
    employees = get_all_employees()

    if search:
        employees = [
            employee for employee in employees
            if search.lower() in employee["name"].lower()
            or search.lower() in employee["department"].lower()
        ]

    return render_template("index.html", employees=employees)


@main.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    department = request.form.get("department", "").strip()
    salary = request.form.get("salary", "").strip()

    if not all([name, email, department, salary]):
        flash("All fields are required.", "error")
        return redirect(url_for("main.index"))

    try:
        salary = float(salary)
        if salary <= 0:
            raise ValueError

        add_employee(name, email, department, salary)
        flash("Employee added successfully.", "success")

    except ValueError:
        flash("Salary must be a positive number.", "error")

    except Exception:
        flash("Unable to add employee. Check whether the email already exists.", "error")

    return redirect(url_for("main.index"))


@main.route("/update/<int:employee_id>", methods=["POST"])
def update(employee_id):
    employee = get_employee(employee_id)

    if not employee:
        flash("Employee not found.", "error")
        return redirect(url_for("main.index"))

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    department = request.form.get("department", "").strip()
    salary = request.form.get("salary", "").strip()

    if not all([name, email, department, salary]):
        flash("All fields are required.", "error")
        return redirect(url_for("main.index"))

    try:
        salary = float(salary)
        if salary <= 0:
            raise ValueError

        update_employee(employee_id, name, email, department, salary)
        flash("Employee updated successfully.", "success")

    except ValueError:
        flash("Salary must be a positive number.", "error")

    except Exception:
        flash("Unable to update employee. Check whether the email already exists.", "error")

    return redirect(url_for("main.index"))


@main.route("/delete/<int:employee_id>", methods=["POST"])
def delete(employee_id):
    if delete_employee(employee_id):
        flash("Employee deleted successfully.", "success")
    else:
        flash("Employee not found.", "error")

    return redirect(url_for("main.index"))
