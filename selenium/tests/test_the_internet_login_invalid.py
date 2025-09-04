from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_the_internet_login_invalido(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "username")))
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("WrongPassword")
    driver.find_element(By.CSS_SELECTOR, "button.radius[type='submit']").click()

    flash = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "flash")))
    assert "Your password is invalid!" in flash.text
