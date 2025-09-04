from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_orangehrm_login(driver):
    driver.get("http://opensource-demo.orangehrmlive.com/")
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.NAME, "username")))
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    WebDriverWait(driver, 20).until(EC.any_of(
        EC.url_contains("/dashboard"),
        EC.visibility_of_element_located((By.XPATH, "//h6[contains(., 'Dashboard')]"))
    ))
    assert "/dashboard" in driver.current_url or "Dashboard" in driver.page_source
