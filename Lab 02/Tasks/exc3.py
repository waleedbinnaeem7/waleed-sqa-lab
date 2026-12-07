import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_forms.asp")

text_inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]'
)

print("Total Text Input Fields:", len(text_inputs))

for field in text_inputs:
    print("Input ID:", field.get_attribute("id"))
    print("Input Name:", field.get_attribute("name"))

time.sleep(5)
driver.quit()