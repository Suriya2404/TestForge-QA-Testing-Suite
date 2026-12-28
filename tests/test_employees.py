
import pytest

import app.models as models
from app import create_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Use an isolated database for automated tests
    test_database = tmp_path / "testforge_test.db"

    monkeypatch.setattr(models, "DATABASE_PATH", test_database)

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_homepage_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Employee Management" in response.data


def test_add_employee(client):
    response = client.post("/add", data={
        "name": "Rahul Sharma",
        "email": "rahul@testforge.com",
        "department": "Engineering",
        "salary": "600000"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Employee added successfully" in response.data


def test_duplicate_email(client):
    employee = {
        "name": "Rahul Sharma",
        "email": "rahul@testforge.com",
        "department": "Engineering",
        "salary": "600000"
    }

    client.post("/add", data=employee)

    employee["name"] = "Arjun Kumar"

    response = client.post(
        "/add",
        data=employee,
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Unable to add employee" in response.data
    assert len(models.get_all_employees()) == 1


def test_negative_salary(client):
    response = client.post("/add", data={
        "name": "Arjun Kumar",
        "email": "arjun@testforge.com",
        "department": "Engineering",
        "salary": "-50000"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Salary must be a positive number" in response.data
    assert len(models.get_all_employees()) == 0


def test_search_employee(client):
    client.post("/add", data={
        "name": "Rahul Sharma",
        "email": "rahul@testforge.com",
        "department": "Engineering",
        "salary": "600000"
    })

    response = client.get("/?search=Rahul")

    assert response.status_code == 200
    assert b"Rahul Sharma" in response.data


def test_update_employee(client):
    employee_id = models.add_employee(
        "Rahul Sharma",
        "rahul@testforge.com",
        "Engineering",
        600000
    )

    response = client.post(
        f"/update/{employee_id}",
        data={
            "name": "Rahul Sharma",
            "email": "rahul@testforge.com",
            "department": "Quality Assurance",
            "salary": "650000"
        },
        follow_redirects=True
    )

    updated = models.get_employee(employee_id)

    assert response.status_code == 200
    assert updated["department"] == "Quality Assurance"
    assert updated["salary"] == 650000


def test_delete_employee(client):
    employee_id = models.add_employee(
        "Rahul Sharma",
        "rahul@testforge.com",
        "Engineering",
        600000
    )

    response = client.post(
        f"/delete/{employee_id}",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert models.get_employee(employee_id) is None
