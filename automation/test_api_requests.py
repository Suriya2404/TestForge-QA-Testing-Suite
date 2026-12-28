
import requests
import time

BASE_URL = "http://127.0.0.1:5000/api/employees"


def run_api_tests():
    # Generate a unique email for this test run
    email = f"requests.test.{time.time_ns()}@testforge.com"

    employee = {
        "name": "Requests API Tester",
        "email": email,
        "department": "Quality Assurance",
        "salary": 800000
    }

    print("\nStarting live API integration tests...\n")

    # TEST 1: GET all employees
    response = requests.get(BASE_URL)

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    print("TEST 1 PASSED: GET all employees")

    # TEST 2: POST create employee
    response = requests.post(BASE_URL, json=employee)

    assert response.status_code == 201

    employee_id = response.json()["employee_id"]

    print("TEST 2 PASSED: POST create employee")

    # TEST 3: GET specific employee
    response = requests.get(f"{BASE_URL}/{employee_id}")

    assert response.status_code == 200
    assert response.json()["email"] == email

    print("TEST 3 PASSED: GET specific employee")

    # TEST 4: PUT update employee
    updated_employee = employee.copy()
    updated_employee["department"] = "Engineering"
    updated_employee["salary"] = 850000

    response = requests.put(
        f"{BASE_URL}/{employee_id}",
        json=updated_employee
    )

    assert response.status_code == 200

    print("TEST 4 PASSED: PUT update employee")

    # TEST 5: Verify updated employee
    response = requests.get(f"{BASE_URL}/{employee_id}")

    assert response.status_code == 200
    assert response.json()["department"] == "Engineering"
    assert response.json()["salary"] == 850000

    print("TEST 5 PASSED: Updated employee details verified")

    # TEST 6: Reject duplicate email
    duplicate_employee = employee.copy()
    duplicate_employee["name"] = "Duplicate Tester"

    response = requests.post(BASE_URL, json=duplicate_employee)

    assert response.status_code == 409

    print("TEST 6 PASSED: Duplicate email rejected")

    # TEST 7: Reject negative salary
    invalid_employee = employee.copy()
    invalid_employee["email"] = f"invalid.{time.time_ns()}@testforge.com"
    invalid_employee["salary"] = -10000

    response = requests.post(BASE_URL, json=invalid_employee)

    assert response.status_code == 400

    print("TEST 7 PASSED: Negative salary rejected")

    # TEST 8: DELETE employee
    response = requests.delete(f"{BASE_URL}/{employee_id}")

    assert response.status_code == 200

    print("TEST 8 PASSED: Employee deleted")

    # TEST 9: Verify deleted employee
    response = requests.get(f"{BASE_URL}/{employee_id}")

    assert response.status_code == 404

    print("TEST 9 PASSED: Deleted employee returns 404")

    print("\n====================================")
    print("ALL 9 LIVE API TESTS PASSED")
    print("====================================")


if __name__ == "__main__":
    run_api_tests()
