
# TESTFORGE
## Software Quality Assurance Test Plan

**Project Name:** TestForge - Employee Management System  
**Document Type:** Software Test Plan  
**Version:** 1.0  
**Testing Approach:** Manual and Automated Testing  
**Application Type:** Web Application  

---

## 1. Introduction

TestForge is a web-based Employee Management System developed to demonstrate software quality assurance and testing practices.

The application allows users to create, view, search, update and delete employee records. It uses Flask for backend development and SQLite for database management.

This test plan defines the testing objectives, scope, strategy, environment and deliverables for validating the application's functionality and reliability.

## 2. Testing Objectives

- Verify that all employee management functions work correctly.
- Validate user input and error-handling mechanisms.
- Verify database operations and data integrity.
- Test REST API endpoints and HTTP responses.
- Automate functional test scenarios using Pytest.
- Automate browser interactions using Selenium.
- Validate API behaviour using Python Requests.
- Identify and document software defects.

## 3. Scope of Testing

### 3.1 In Scope

- Employee creation.
- Employee retrieval and listing.
- Employee search.
- Employee information updates.
- Employee deletion.
- Duplicate email validation.
- Salary validation.
- Required field validation.
- REST API endpoint testing.
- Database operation testing.
- Browser-based functional testing.
- Automated regression testing.

### 3.2 Out of Scope

- Performance and load testing.
- Security penetration testing.
- Cross-browser compatibility testing.
- Production deployment testing.
- Multi-user concurrency testing.

## 4. Testing Methodology

The following testing methods are used:

**Manual Testing:**  
Functional workflows are executed manually through the web interface to verify expected behaviour.

**Unit and Application Testing:**  
Pytest is used to automate application-level test scenarios with an isolated test database.

**UI Automation Testing:**  
Selenium WebDriver is used to automate browser interactions such as employee creation, searching, updating and deletion.

**API Testing:**  
Flask's test client is used to validate API endpoints and response codes.

**API Integration Testing:**  
Python Requests is used to send HTTP requests to the running Flask application and verify actual API responses.

**Database Testing:**  
SQLite database operations are validated through application workflows and automated tests.

## 5. Testing Environment

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Backend Framework | Flask |
| Database | SQLite |
| Testing Framework | Pytest |
| UI Automation | Selenium WebDriver |
| API Testing | Python Requests |
| Browser | Microsoft Edge |
| IDE | PyCharm |
| Operating System | Windows |

## 6. Entry Criteria

- Application development is completed.
- Database connection is configured.
- Required Python packages are installed.
- Testing environment is available.
- Application is accessible for testing.

## 7. Exit Criteria

- Planned test cases have been executed.
- Test results are documented.
- Identified defects are recorded.
- Critical functional issues are resolved or clearly documented.
- Test execution results are reviewed.

## 8. Test Deliverables

- Software Test Plan.
- Functional Test Cases.
- Automated Pytest Scripts.
- Selenium UI Automation Scripts.
- API Test Scripts.
- Defect Report.
- Test Execution Report.
- Test Evidence and Screenshots.

## 9. Risks and Limitations

- Testing is performed in a local development environment.
- No production deployment or real-world user testing is included.
- Performance and security testing are outside the current scope.
- Browser automation depends on the availability of the local Flask server.

## 10. Conclusion

This test plan establishes a structured approach to validating the TestForge Employee Management System through manual testing, automated functional testing, browser automation, API testing and database validation.

The objective is to demonstrate practical software quality assurance techniques and provide documented evidence of application testing.
