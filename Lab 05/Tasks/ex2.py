import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("IMPLICIT WAIT TEST")

driver = webdriver.Chrome()

try:

    driver.implicitly_wait(15)

    driver.get("https://demoqa.com/dynamic-properties")

    start_time = time.time()

    button = driver.find_element(By.ID, "visibleAfter")

    end_time = time.time()

    implicit_time = end_time - start_time

    print("Button Found:", button.text)
    print("Implicit Wait Time:", round(implicit_time, 2), "seconds")

    time.sleep(3)

finally:

    driver.quit()

print("\nEXPLICIT WAIT TEST")

driver = webdriver.Chrome()

try:

    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    start_time = time.time()

    button = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "visibleAfter")
        )
    )

    end_time = time.time()

    explicit_time = end_time - start_time

    print("Button Found:", button.text)
    print("Explicit Wait Time:", round(explicit_time, 2), "seconds")

    time.sleep(3)

finally:

    time.sleep(3)
    driver.quit()

print("\nWAIT COMPARISON")

print("Implicit Wait:", round(implicit_time, 2), "seconds")
print("Explicit Wait:", round(explicit_time, 2), "seconds")

print("Both waits located the delayed button successfully.")