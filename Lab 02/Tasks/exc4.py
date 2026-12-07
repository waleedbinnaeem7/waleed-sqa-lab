import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")

xpath = '//table[@id="customers"]//tr[3]/td[2]'

cell = driver.find_element(By.XPATH, xpath)

print("Text of the Table Cell:", cell.text)

time.sleep(5)
driver.quit()