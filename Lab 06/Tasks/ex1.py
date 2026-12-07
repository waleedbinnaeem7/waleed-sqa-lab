import time
from selenium import webdriver

driver = webdriver.Chrome()

try:

    driver.maximize_window()

    print("Opening Wikipedia...")

    driver.get("https://www.wikipedia.org")
    time.sleep(3)

    driver.save_screenshot("wikipedia_screenshot.png")

    print("Wikipedia screenshot saved successfully.")

    print("\nOpening Python.org...")

    driver.get("https://www.python.org")
    time.sleep(3)

    driver.save_screenshot("python_screenshot.png")

    print("Python screenshot saved successfully.")

    print("\nOpening Selenium.dev...")

    driver.get("https://www.selenium.dev")
    time.sleep(3)

    driver.save_screenshot("selenium_screenshot.png")

    print("Selenium screenshot saved successfully.")

finally:
    time.sleep(3)
    driver.quit()