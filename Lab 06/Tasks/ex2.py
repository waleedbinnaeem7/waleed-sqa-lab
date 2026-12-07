import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:

    driver.maximize_window()

    driver.get("https://www.python.org")
    time.sleep(3)

    wait = WebDriverWait(driver, 10)

    header = wait.until(
        EC.visibility_of_element_located(
            (By.TAG_NAME, "header")
        )
    )

    header.screenshot("python_header.png")

    print("Header screenshot saved successfully.")

finally:
    time.sleep(3)
    driver.quit()