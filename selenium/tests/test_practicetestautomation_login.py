from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

LOGIN_URL = "https://practicetestautomation.com/practice-test-login/"
SUCCESS_URL_KEY = "/logged-in-successfully/"
USER = "student"
PWD = "Password123"

def is_bad_gateway(driver):
    return "502 Bad Gateway" in driver.page_source or "502 Bad" in driver.title

def do_login(driver):
    driver.get(LOGIN_URL)
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, "username")))
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys(USER)
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(PWD)
    submit = driver.find_elements(By.ID, "submit")
    if submit:
        submit[0].click()
    else:
        driver.find_element(By.CSS_SELECTOR, "button[type='submit'], input[type='submit']").click()

def test_practicetestautomation_login_valido(driver):
    attempts = 0
    max_attempts = 2
    while attempts < max_attempts:
        do_login(driver)
        try:
            WebDriverWait(driver, 15).until(EC.any_of(
                EC.url_contains(SUCCESS_URL_KEY),
                EC.visibility_of_element_located((By.XPATH, "//*[contains(., 'Logged In Successfully')]"))
            ))
            if SUCCESS_URL_KEY in driver.current_url or "Logged In Successfully" in driver.page_source:
                assert True
                return
        except Exception:
            pass

        if is_bad_gateway(driver):
            attempts += 1
            time.sleep(2)
            continue
        break

    raise AssertionError("Não foi possível validar o login.")
