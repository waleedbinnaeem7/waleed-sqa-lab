import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:

    driver.get("https://demoqa.com/alerts")
    time.sleep(3)

    wait = WebDriverWait(driver, 10)

    driver.find_element(By.ID, "promtButton").click()
    time.sleep(3)

    wait.until(EC.alert_is_present())

    prompt = driver.switch_to.alert

    print("Prompt Message:", prompt.text)

    prompt.send_keys("Babar Azam")

    prompt.accept()
    time.sleep(3)

    response = driver.find_element(By.ID, "promptResult")

    print("Prompt Response:", response.text)

finally:
    time.sleep(3)
    driver.quit()