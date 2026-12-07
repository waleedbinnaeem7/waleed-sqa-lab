from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Website 1 Title:", driver.title)
print("Website 1 URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.python.org")
print("Website 2 Title:", driver.title)
print("Website 2 URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("Website 3 Title:", driver.title)
print("Website 3 URL:", driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("After Back Twice:", driver.title)

driver.forward()
time.sleep(2)

print("After Forward Once:", driver.title)

driver.quit()