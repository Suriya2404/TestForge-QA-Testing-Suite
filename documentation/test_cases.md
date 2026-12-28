
# TESTFORGE
## Software Test Case Document

**Project:** TestForge - Employee Management System  
**Document Version:** 1.0  
**Testing Type:** Manual, Functional, UI Automation and API Testing

---

## 1. Test Case Summary

The following test cases validate the core functionality of the TestForge Employee Management System.

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC001 | Add a valid employee | Employee should be created successfully | Employee created | PASS |
| TC002 | Add employee with duplicate email | Application should reject duplicate email | Duplicate rejected | PASS |
| TC003 | Submit form with empty fields | Required field validation should prevent submission | Browser validation displayed | PASS |
| TC004 | Enter negative salary | Negative salary should be rejected | Browser validation displayed | PASS |
| TC005 | Search employee records | Matching employee should appear; nonexistent search should return no matching record | Search behaviour verified | PASS |
| TC006 | Update employee details | Employee information should be updated | Employee updated successfully | PASS |
| TC007 | Delete employee | Employee record should be deleted | Employee deleted successfully | PASS |

---

## 2. Detailed Manual Test Cases

### TC001 - Add a Valid Employee

**Objective:** Verify that a user can successfully create an employee record.

**Precondition:** Employee Management application is running.

**Test Data:**
- Name: Rahul Sharma
- Email: rahul.sharma@testforge.com
- Department: QA
- Salary: 600000

**Steps:**
1. Open the Employee Management application.
2. Enter the employee's name.
3. Enter a valid email address.
4. Select the QA department.
5. Enter a positive salary.
6. Click Add Employee.

**Expected Result:** Employee should be saved and displayed in the employee directory.

**Actual Result:** Employee was successfully created and displayed.

**Status:** PASS

---

### TC002 - Duplicate Email Validation

**Objective:** Verify that duplicate employee email addresses are rejected.

**Steps:**
1. Create an employee with a valid email address.
2. Attempt to create another employee using the same email.
3. Submit the form.

**Expected Result:** Application should reject the duplicate email and display an error message.

**Actual Result:** Duplicate email was rejected.

**Status:** PASS

---

### TC003 - Empty Field Validation

**Objective:** Verify that mandatory employee fields cannot be submitted empty through the web form.

**Steps:**
1. Open the Add Employee form.
2. Leave the mandatory fields empty.
3. Click Add Employee.

**Expected Result:** Browser required-field validation should prevent form submission.

**Actual Result:** Browser validation prevented submission.

**Status:** PASS

---

### TC004 - Negative Salary Validation

**Objective:** Verify that negative salary values cannot be submitted through the web form.

**Steps:**
1. Enter valid employee details.
2. Enter a negative salary.
3. Attempt to submit the form.

**Expected Result:** Browser validation should prevent submission of a negative salary.

**Actual Result:** Browser validation rejected the negative salary.

**Status:** PASS

---

### TC005 - Employee Search

**Objective:** Verify employee search functionality.

**Steps:**
1. Create or locate an existing employee.
2. Search using the employee's name.
3. Verify the matching employee appears.
4. Search using a nonexistent employee name.
5. Verify that no matching employee is displayed.

**Expected Result:** Matching records should be displayed, while nonexistent searches should return no matching records.

**Actual Result:** Search behaviour was verified for existing and nonexistent employee names.

**Status:** PASS

---

### TC006 - Update Employee Details

**Objective:** Verify that existing employee information can be updated.

**Steps:**
1. Locate an existing employee.
2. Open the Edit option.
3. Change the department to Engineering.
4. Change the salary to 650000.
5. Save the changes.

**Expected Result:** Updated employee information should be displayed.

**Actual Result:** Department and salary were successfully updated.

**Status:** PASS

---

### TC007 - Delete Employee

**Objective:** Verify that an employee record can be deleted.

**Steps:**
1. Locate an existing employee.
2. Click the Delete option.
3. Confirm the deletion.
4. Verify the employee is no longer displayed.

**Expected Result:** Employee record should be removed from the directory.

**Actual Result:** Employee was successfully deleted.

**Status:** PASS

---

## 3. Automated Test Coverage

### 3.1 Pytest Application Tests

**File:** `tests/test_employees.py`

| Test Coverage | Validation |
|---|---|
| Homepage loading | HTTP 200 response and page content |
| Employee creation | Successful employee creation |
| Duplicate email | Duplicate record rejection |
| Negative salary | Invalid salary rejection |
| Employee search | Search result verification |
| Employee update | Updated employee details |
| Employee deletion | Deleted record verification |

**Execution Result:** 7 tests passed.

### 3.2 Selenium UI Automation

**File:** `automation/test_ui.py`

| Test | Validation |
|---|---|
| UI Test 1 | Add employee through browser |
| UI Test 2 | Search employee |
| UI Test 3 | Update employee |
| UI Test 4 | Delete employee |

**Execution Result:** 4 tests passed.

### 3.3 API Automation Tests

**File:** `tests/test_api.py`

| Test | Validation |
|---|---|
| API Test 1 | GET all employees |
| API Test 2 | POST create employee |
| API Test 3 | GET individual employee |
| API Test 4 | PUT update employee |
| API Test 5 | DELETE employee |
| API Test 6 | Duplicate email rejection |
| API Test 7 | Negative salary rejection |
| API Test 8 | Missing field validation |

**Execution Result:** 8 tests passed.

### 3.4 Live API Integration Tests

**File:** `automation/test_api_requests.py`

| Test | Validation |
|---|---|
| API Test 1 | Retrieve all employees |
| API Test 2 | Create employee |
| API Test 3 | Retrieve specific employee |
| API Test 4 | Update employee |
| API Test 5 | Verify updated information |
| API Test 6 | Reject duplicate email |
| API Test 7 | Reject negative salary |
| API Test 8 | Delete employee |
| API Test 9 | Verify deleted employee returns 404 |

**Execution Result:** 9 tests passed.

---

## 4. Overall Test Execution Summary

| Testing Category | Tests Executed | Passed |
|---|---:|---:|
| Manual Testing | 7 | 7 |
| Pytest Automation | 7 | 7 |
| Selenium UI Automation | 4 | 4 |
| API Automation | 8 | 8 |
| Live API Integration | 9 | 9 |
| **Total** | **35** | **35** |

---

## 5. Conclusion

The TestForge Employee Management System was evaluated through manual testing, automated application testing, browser automation and API integration testing.

All 35 recorded test executions passed during the documented test runs.

The test activities covered employee management workflows, input validation, database operations, REST API functionality and browser-based interactions.
