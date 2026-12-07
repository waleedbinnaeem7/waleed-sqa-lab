import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:

    driver.get("https://demoqa.com/dynamic-properties")
    time.sleep(3)

    wait = WebDriverWait(driver, 15)

    print("BUTTON 1: Enable After 5 Seconds")

    button1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    button1.click()

    print("Button 1 clicked successfully.")
    time.sleep(3)

    print("\nBUTTON 2: Color Change")

    # Wait until button color becomes red
    button2 = wait.until(
        lambda driver: driver.find_element(
            By.ID, "colorChange"
        ).value_of_css_property("color") == "rgb(220, 53, 69)"
    )

    button2 = driver.find_element(By.ID, "colorChange")
    button2.click()

    print("Button 2 clicked successfully after color change.")
    time.sleep(3)

    print("\nBUTTON 3: Visible After 5 Seconds")

    button3 = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )

    button3.click()

    print("Button 3 clicked successfully.")
    time.sleep(3)

finally:
    time.sleep(3)
    driver.quit()