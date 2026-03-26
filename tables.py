import pytest
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.implicitly_wait(7)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

#handling tables

tableContent = driver.find_element(By.XPATH,"//table[@id='product']//td[text()='Rahul Shetty']")
print(tableContent.text)


#handliing table wtih scroll
dynamicTableContent = driver.find_element(By.XPATH,"//table[@id='product']//td[text()='Businessman']")
print(dynamicTableContent.text)

#handelling the scroll to the bottom and top
scrollable_div = driver.find_element(By.CSS_SELECTOR, ".tableFixHead")
driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scrollable_div)

#hovering on the element
hover_element = driver.find_element(By.ID, "mousehover")
actions = ActionChains(driver)
actions.move_to_element(hover_element).perform()
# driver.find_element(By.LINK_TEXT, "Top").click() #this is to click on the options that appear after hovering

#for iframe
# Switch to iframe
iframe = driver.find_element(By.ID, "courses-iframe")
driver.switch_to.frame(iframe)
# Perform action inside iframe
driver.find_element(By.LINK_TEXT, "Courses").click()
# Switch back
driver.switch_to.default_content()







time.sleep(2)
input("Press Enter to close...")