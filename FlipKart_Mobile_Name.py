import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.flipkart.com/search?q=samsung%20phones&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off")
driver.maximize_window()
driver.implicitly_wait(10)
mobile_ele = driver.find_element(By.XPATH,"//div[@data-id='MOBH88FYGHGAFPHX']//a/div[@class='yKfJKb row']/div/div[@class='KzDlHZ']")
driver.execute_script("arguments[0].scrollIntoView(true);",mobile_ele)
mobile_name = mobile_ele.text
print(mobile_name)
time.sleep(5)