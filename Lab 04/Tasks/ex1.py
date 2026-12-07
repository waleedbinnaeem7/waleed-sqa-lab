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

    driver.find_element(By.ID, "alertButton").click()
    time.sleep(3)
    
    wait.until(EC.alert_is_present())

    alert = driver.switch_to.alert

    print("Alert Text:", alert.text)

    alert.accept()
    time.sleep(3)

    print("Simple Alert Accepted")

finally:
    time.sleep(3)
    driver.quit()