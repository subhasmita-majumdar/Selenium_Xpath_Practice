import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://practice.expandtesting.com/dynamic-table")
driver.maximize_window()
driver.implicitly_wait(10)

#using relative reference
cpu_table_ele1 = driver.find_element(By.XPATH,"//td[text()='Chrome']/../td[contains(text(),'%')]")

#using axes
cpu_table_ele2 = driver.find_element(By.XPATH,"//td[text()='Chrome']/following-sibling::td[contains(text(),'%')]")

driver.execute_script("arguments[0].scrollIntoView(true);",cpu_table_ele1)
cpu_value_table = cpu_table_ele2.text
cpu_value_highlighted = driver.find_element(By.ID,"chrome-cpu").text
chrome_cpu_val = cpu_value_highlighted.split(':')[1].strip()
time.sleep(5)
assert cpu_value_table == chrome_cpu_val
print(cpu_value_table)
print(chrome_cpu_val)
