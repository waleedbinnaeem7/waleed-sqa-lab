from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")
time.sleep(5)

first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Alex")

last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Thomson")

email = driver.find_element(By.ID, "userEmail")
email.send_keys("pncalexthomson@gmail.com")

gender = driver.find_element(
    By.CSS_SELECTOR, 'label[for="gender-radio-1"]'
)
gender.click()

mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("+923001234567")

print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender Selected:", driver.find_element(
    By.ID, "gender-radio-1"
).is_selected())
print("Mobile Number:", mobile.get_attribute("value"))

driver.quit()