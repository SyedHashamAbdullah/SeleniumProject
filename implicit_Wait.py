from selenium import webdriver
from selenium.webdriver.common.by import By



browser = webdriver.Firefox()
browser.implicitly_wait(10) # it will wait 10 sec max for any element but if it find any element with in 10 sec it will move fwd
browser.maximize_window()
browser.get("https://www.saucedemo.com/")

browser.find_element(By.ID, value="user-name").send_keys('standard_user')
browser.find_element(By.ID, value="password").send_keys('secret_sauce')
browser.find_element(By.ID, value="login-button").click()
browser.find_element(By.XPATH,value="//button[@id='react-burger-menu-btn']").click()
browser.find_element(By.XPATH,value="//a[@id='logout_sidebar_link']").click()

browser.quit()













