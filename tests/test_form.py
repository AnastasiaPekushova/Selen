import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
#Selenium Manager will auto-download the appropriate driver
    options = Options()
    options.add_argument("--headless")  # run without UI
    options.add_argument("--no-sandbox")  # required in many CI environments
    options.add_argument("--disable-dev-shm-usage")  # overcome limited /dev/shm size on Linux
 
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)

    yield driver
    driver.quit()
    
def test_successful_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    login_input = driver.find_element(By.ID, "username")
    login_input.clear()
    login_input.send_keys("tomsmith")

    password_input = driver.find_element(By.ID, "password")
    password_input.clear()
    password_input.send_keys("SuperSecretPassword!")

    submit_button = driver.find_element(By.CSS_SELECTOR, "button.radius")
    submit_button.click()

    success_message = driver.find_element(By.ID, "flash")
    assert "You logged into a secure area!" in success_message.text

def test_negative_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    login_input = driver.find_element(By.ID, "username")
    login_input.clear()
    login_input.send_keys("babayka")

    password_input = driver.find_element(By.ID, "password")
    password_input.clear()
    password_input.send_keys("SuperSecretPassword!")

    submit_button = driver.find_element(By.CSS_SELECTOR, "button.radius")
    submit_button.click()

    success_message = driver.find_element(By.ID, "flash")
    assert "Your username is invalid!" in success_message.text
            


