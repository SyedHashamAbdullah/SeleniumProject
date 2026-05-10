from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.maximize_window()
browser.get("https://www.selenium.dev/")
browser.switch_to.new_window()
browser.get("https://playwright.dev/")

# to count number of tab len is used
numbers_of_tab = len(browser.window_handles)
print(numbers_of_tab)

# to get the value of tabs
value_of_tab = browser.window_handles
print(value_of_tab)

#to get value of current tab value only
current_tab_value = browser.current_window_handle
print(current_tab_value)

# to click on link in new tab
browser.find_element(By.CSS_SELECTOR,value=".getStarted_Sjon").click()
sleep(5)

#move back to 1st tab 0 here show index value which start from 0 for 1st tab
Firsttab = browser.window_handles[0]
if current_tab_value != Firsttab:
    browser.switch_to.window(Firsttab)

#click on download in 1st tab
browser.find_element(By.XPATH,value="//span[normalize-space()='Downloads']").click()


sleep(5)
browser.quit()