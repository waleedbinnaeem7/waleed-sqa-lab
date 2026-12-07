from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(5)

checkbox = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="checkbox"]'
)[0]

initial_state = checkbox.is_selected()
print("Initial Checkbox State:", initial_state)

checkbox.click()
time.sleep(4)

after_first_click = checkbox.is_selected()
print("After First Click:", after_first_click)

checkbox.click()
time.sleep(4)

final_state = checkbox.is_selected()
print("After Second Click:", final_state)

if initial_state == final_state:
    print("Result: Checkbox returned to its original state.")
else:
    print("Result: Checkbox state did not return to original.")

driver.quit()