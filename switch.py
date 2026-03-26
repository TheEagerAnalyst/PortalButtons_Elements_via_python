import pytest
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.implicitly_wait(7)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR, "input.radioButton").click()
driver.find_element(By.ID,"autocomplete").send_keys("Kritika_Katiyar")
driver.find_element(By.CSS_SELECTOR,"option[value='option3']").click()
wait = WebDriverWait(driver,10)
driver.find_element(By.ID,"checkBoxOption2").click()
#handeling the new window getting opened on selection of button
# Step 1: Store main window
main_window = driver.current_window_handle
# Step 2: Open new window
driver.find_element(By.ID, "openwindow").click()
# Step 3: Get all windows
all_windows = driver.window_handles
# Step 4: Switch to new window
for window in all_windows:
    if window != main_window:
        driver.switch_to.window(window)
        break
print("New Window Title:", driver.title)
# Step 5: Switch back to main window
driver.switch_to.window(main_window)
print("Back to Main Window:", driver.title)

#Now code for the newly opened tab
new_tab = driver.current_window_handle
driver.find_element(By.ID, "opentab").click()
all_tab = driver.window_handles
for tab in all_tab:
    if tab != new_tab:
        driver.switch_to.window(tab)
        break

driver.switch_to.window(new_tab)
print("New tab title:", driver.title)

# accepting the switch to alert java window example
driver.find_element(By.ID,"name").send_keys("Kritika_Katiyar")
driver.find_element(By.ID,"alertbtn").click()
alertJava = driver.switch_to.alert
print(alertJava.text)
alertJava.accept()
print("Window closed successfully")

#declining/accepting the switch to alert java window example
driver.find_element(By.ID,"name").send_keys("Kritika_Katiyar")
driver.find_element(By.ID,"confirmbtn").click()
alertJava = driver.switch_to.alert
print(alertJava.text)
alertJava.dismiss() #use alertJava.accept() for OK


print("Window closed successfully")