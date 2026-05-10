from scipy.constants import value
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


browser = webdriver.Firefox()

browser.maximize_window()
browser.get("https://www.saucedemo.com/")

browser.find_element(By.ID, value="user-name").send_keys('standard_user')
browser.find_element(By.ID, value="password").send_keys('secret_sauce')
browser.find_element(By.ID, value="login-button").click()
browser.find_element(By.XPATH,value="//button[@id='react-burger-menu-btn']").click()

element = WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.XPATH,"//a[@id='logout_sidebar_link']")))

element.click()

browser.quit()













