from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.google.com")
print("First Website Title:", driver.title)
print("First Website URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("Second Website Title:", driver.title)
print("Second Website URL:", driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)
print("Title After Back:", driver.title)

driver.forward()
time.sleep(2)
print("Title After Forward:", driver.title)

driver.refresh()
time.sleep(2)
print("Title After Refresh:", driver.title)

driver.quit()