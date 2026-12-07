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

    driver.find_element(By.ID, "confirmButton").click()
    time.sleep(3)
    
    wait.until(EC.alert_is_present())

    confirm = driver.switch_to.alert

    print("Confirm Text:", confirm.text)

    confirm.dismiss()
    time.sleep(3)

    result = driver.find_element(By.ID, "confirmResult")

    print("Confirm Result:", result.text)

finally:
    time.sleep(3)
    driver.quit()