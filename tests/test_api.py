
import pytest

import app.models as models
from app import create_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Create an isolated database for API testing
    test_database = tmp_path / "test_api.db"
    monkeypatch.setattr(models, "DATABASE_PATH", test_database)

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def valid_employee():
    return {
        "name": "Test API User",
        "email": "apiuser@testforge.com",
        "department": "Quality Assurance",
        "salary": 700000
    }


# TEST 1: Retrieve all employees
def test_get_employees(client):
    response = client.get("/api/employees")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


# TEST 2: Create an employee
def test_create_employee(client):
    response = client.post(
        "/api/employees",
        json=valid_employee()
    )

    assert response.status_code == 201
    assert response.get_json()["message"] == "Employee created successfully."


# TEST 3: Retrieve a specific employee
def test_get_single_employee(client):
    create_response = client.post(
        "/api/employees",
        json=valid_employee()
    )

    employee_id = create_response.get_json()["employee_id"]

    response = client.get(f"/api/employees/{employee_id}")

    assert response.status_code == 200
    assert response.get_json()["name"] == "Test API User"


# TEST 4: Update an employee
def test_update_employee(client):
    create_response = client.post(
        "/api/employees",
        json=valid_employee()
    )

    employee_id = create_response.get_json()["employee_id"]

    updated_data = valid_employee()
    updated_data["department"] = "Engineering"
    updated_data["salary"] = 750000

    response = client.put(
        f"/api/employees/{employee_id}",
        json=updated_data
    )

    assert response.status_code == 200

    employee = client.get(
        f"/api/employees/{employee_id}"
    ).get_json()

    assert employee["department"] == "Engineering"
    assert employee["salary"] == 750000


# TEST 5: Delete an employee
def test_delete_employee(client):
    create_response = client.post(
        "/api/employees",
        json=valid_employee()
    )

    employee_id = create_response.get_json()["employee_id"]

    response = client.delete(
        f"/api/employees/{employee_id}"
    )

    assert response.status_code == 200

    check_response = client.get(
        f"/api/employees/{employee_id}"
    )

    assert check_response.status_code == 404


# TEST 6: Reject duplicate email
def test_duplicate_email(client):
    employee = valid_employee()

    client.post("/api/employees", json=employee)

    duplicate = employee.copy()
    duplicate["name"] = "Another User"

    response = client.post(
        "/api/employees",
        json=duplicate
    )

    assert response.status_code == 409


# TEST 7: Reject negative salary
def test_negative_salary(client):
    employee = valid_employee()
    employee["salary"] = -50000

    response = client.post(
        "/api/employees",
        json=employee
    )

    assert response.status_code == 400
    assert "Salary must be positive" in response.get_json()["error"]


# TEST 8: Reject missing fields
def test_missing_employee_fields(client):
    response = client.post(
        "/api/employees",
        json={
            "name": "Incomplete User",
            "email": "incomplete@testforge.com"
        }
    )

    assert response.status_code == 400
