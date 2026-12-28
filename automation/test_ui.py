
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


def test_employee_management_ui():

    # Launch Microsoft Edge
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 10)

    try:
        driver.maximize_window()
        driver.get("http://127.0.0.1:5000")

        # Generate unique test data
        email = f"selenium.qa.{time.time_ns()}@testforge.com"

        # TEST 1: Add employee
        add_form = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, 'form[action="/add"]')
            )
        )

        add_form.find_element(By.NAME, "name").send_keys(
            "Selenium Test User"
        )

        add_form.find_element(By.NAME, "email").send_keys(email)

        Select(
            add_form.find_element(By.NAME, "department")
        ).select_by_visible_text("Quality Assurance")

        add_form.find_element(By.NAME, "salary").send_keys("700000")

        add_form.find_element(
            By.CSS_SELECTOR, 'button[type="submit"]'
        ).click()

        row_xpath = (
            f"//tr[.//small[contains(@class,'email') "
            f"and normalize-space()='{email}']]"
        )

        employee_row = wait.until(
            EC.visibility_of_element_located((By.XPATH, row_xpath))
        )

        assert "Selenium Test User" in employee_row.text
        print("TEST 1 PASSED: Employee created through browser")

        # TEST 2: Search employee
        search_box = wait.until(
            EC.presence_of_element_located(
                (By.NAME, "search")
            )
        )

        search_box.send_keys("Selenium Test User")

        driver.find_element(
            By.CSS_SELECTOR, 'form.search-form button[type="submit"]'
        ).click()

        employee_row = wait.until(
            EC.visibility_of_element_located((By.XPATH, row_xpath))
        )

        assert email in employee_row.text
        print("TEST 2 PASSED: Employee search works")

        # TEST 3: Update employee
        edit_button = employee_row.find_element(
            By.CSS_SELECTOR, "details.edit-details summary"
        )
        edit_button.click()

        edit_form = employee_row.find_element(
            By.CSS_SELECTOR, "form.edit-form"
        )

        department_field = edit_form.find_element(
            By.NAME, "department"
        )
        department_field.clear()
        department_field.send_keys("Engineering")

        salary_field = edit_form.find_element(
            By.NAME, "salary"
        )
        salary_field.clear()
        salary_field.send_keys("750000")

        edit_form.find_element(
            By.CSS_SELECTOR, 'button[type="submit"]'
        ).click()

        employee_row = wait.until(
            EC.visibility_of_element_located((By.XPATH, row_xpath))
        )

        assert "Engineering" in employee_row.text
        assert "750000.00" in employee_row.text

        print("TEST 3 PASSED: Employee updated through browser")

        # TEST 4: Delete employee
        delete_form = employee_row.find_element(
            By.CSS_SELECTOR, 'form[action^="/delete/"]'
        )

        delete_form.find_element(
            By.CSS_SELECTOR, 'button[type="submit"]'
        ).click()

        alert = wait.until(EC.alert_is_present())
        alert.accept()

        wait.until(
            EC.invisibility_of_element_located((By.XPATH, row_xpath))
        )

        print("TEST 4 PASSED: Employee deleted through browser")

    finally:
        driver.quit()
