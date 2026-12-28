
from flask import Blueprint, request, jsonify

from app.models import (
    get_all_employees,
    get_employee,
    add_employee,
    update_employee,
    delete_employee
)

api = Blueprint("api", __name__, url_prefix="/api")


def validate_employee(data):
    if not isinstance(data, dict):
        return "Request body must be a JSON object."

    required = ["name", "email", "department", "salary"]

    if not all(data.get(field) is not None and str(data.get(field)).strip()
               for field in required):
        return "All fields are required."

    if not isinstance(data["salary"], (int, float)) or isinstance(data["salary"], bool):
        return "Salary must be a number."

    if data["salary"] <= 0:
        return "Salary must be positive."

    if "@" not in data["email"] or "." not in data["email"].split("@")[-1]:
        return "Please provide a valid email address."

    return None


@api.route("/employees", methods=["GET"])
def list_employees():
    return jsonify(get_all_employees()), 200


@api.route("/employees", methods=["POST"])
def create_employee():
    data = request.get_json(silent=True)
    error = validate_employee(data)

    if error:
        return jsonify({"error": error}), 400

    try:
        employee_id = add_employee(
            data["name"].strip(),
            data["email"].strip(),
            data["department"].strip(),
            data["salary"]
        )

        return jsonify({
            "message": "Employee created successfully.",
            "employee_id": employee_id
        }), 201

    except Exception:
        return jsonify({
            "error": "Employee email already exists or database operation failed."
        }), 409


@api.route("/employees/<int:employee_id>", methods=["GET"])
def retrieve_employee(employee_id):
    employee = get_employee(employee_id)

    if not employee:
        return jsonify({"error": "Employee not found."}), 404

    return jsonify(employee), 200


@api.route("/employees/<int:employee_id>", methods=["PUT"])
def modify_employee(employee_id):
    if not get_employee(employee_id):
        return jsonify({"error": "Employee not found."}), 404

    data = request.get_json(silent=True)
    error = validate_employee(data)

    if error:
        return jsonify({"error": error}), 400

    try:
        update_employee(
            employee_id,
            data["name"].strip(),
            data["email"].strip(),
            data["department"].strip(),
            data["salary"]
        )

        return jsonify({
            "message": "Employee updated successfully."
        }), 200

    except Exception:
        return jsonify({
            "error": "Email already exists or database operation failed."
        }), 409


@api.route("/employees/<int:employee_id>", methods=["DELETE"])
def remove_employee(employee_id):
    if not delete_employee(employee_id):
        return jsonify({"error": "Employee not found."}), 404

    return jsonify({
        "message": "Employee deleted successfully."
    }), 200
