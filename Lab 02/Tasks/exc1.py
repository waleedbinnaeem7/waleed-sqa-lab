from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

links = driver.find_elements(By.TAG_NAME, "a")

total_links = len(links)

print("Total Links on Wikipedia:", total_links)

driver.quit()