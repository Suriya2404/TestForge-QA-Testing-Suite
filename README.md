
# TestForge - Software Quality Assurance & Testing Suite

TestForge is a web-based Employee Management System developed to demonstrate practical Software Quality Assurance (QA), manual testing, automated testing, UI automation and REST API testing.

The project combines a functional Flask application with a structured testing suite using Pytest, Selenium WebDriver and Python Requests.

## Project Objectives

- Develop a functional web application for employee management.
- Perform manual functional testing.
- Automate application tests using Pytest.
- Automate browser workflows using Selenium.
- Validate REST API endpoints.
- Perform live API integration testing using Requests.
- Document test cases, execution results and defects.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and test scripting |
| Flask | Web application and REST API |
| SQLite | Database management |
| HTML and CSS | Frontend interface |
| Pytest | Automated testing |
| Selenium WebDriver | Browser automation |
| Python Requests | API integration testing |
| Microsoft Edge | Browser testing |
| PyCharm | Development environment |

## Key Application Features

- Add new employee records.
- View employee directory.
- Search employees by name and department.
- Update employee information.
- Delete employee records.
- Validate mandatory fields.
- Prevent duplicate email addresses.
- Validate salary values.

## Testing Coverage

### 1. Manual Testing
Seven functional test cases covering employee creation, duplicate email validation, input validation, search, update and deletion.

### 2. Pytest Automation
Seven automated application tests covering core functionality and validation.

### 3. Selenium UI Automation
Four browser automation tests covering employee creation, searching, updating and deleting.

### 4. API Automation
Eight API tests covering GET, POST, PUT, DELETE and invalid input scenarios.

### 5. Live API Integration Testing
Nine tests using Python Requests to validate the running Flask application's REST API.

## Test Execution Summary

| Testing Category | Executed | Passed |
|---|---:|---:|
| Manual Testing | 7 | 7 |
| Pytest Automation | 7 | 7 |
| Selenium UI Automation | 4 | 4 |
| API Automation | 8 | 8 |
| Live API Integration | 9 | 9 |
| **Total** | **35** | **35** |

All 35 recorded test executions passed.

## Project Structure

```text
TestForge/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   └── api.py
│
├── tests/
│   ├── test_employees.py
│   └── test_api.py
│
├── automation/
│   ├── test_ui.py
│   └── test_api_requests.py
│
├── database/
│   └── testforge.db
│
├── documentation/
│   ├── test_plan.md
│   ├── test_cases.md
│   ├── defect_report.md
│   └── test_execution_report.md
│
├── reports/
│
├── templates/
├── static/
│
├── run.py
├── requirements.txt
├── pytest.ini
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.12 or compatible version.
- PyCharm or another Python IDE.
- Microsoft Edge for Selenium UI automation.

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd TestForge
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python run.py
```

Open the application:

```text
http://127.0.0.1:5000
```

## Running Automated Tests

### Run Pytest Application Tests

```bash
python -m pytest tests/test_employees.py -v
```

### Run API Tests

```bash
python -m pytest tests/test_api.py -v
```

### Run Selenium UI Automation

First, start the Flask application in another terminal.

Then execute:

```bash
python automation/test_ui.py
```

### Run Live API Integration Tests

Keep the Flask server running and execute:

```bash
python automation/test_api_requests.py
```

## QA Documentation

Detailed QA documentation is available in the `documentation/` folder:

- Test Plan
- Test Case Document
- Defect Report
- Test Execution Report

## Current Testing Limitations

- No performance or load testing.
- No penetration testing.
- No cross-browser compatibility testing.
- No production deployment testing.

## Conclusion

TestForge demonstrates practical experience in software testing, functional validation, Python automation, Selenium browser testing, REST API testing and QA documentation.

The project was built to explore and apply real-world software quality assurance workflows.
