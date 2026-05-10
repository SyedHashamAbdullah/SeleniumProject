import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import json

with open('testdata.json', 'r') as file:
    test_data = json.load(file) # load json file in test_data



for data in test_data['users']:   # username and password are inside users in json file so loop it
    browser = webdriver.Firefox()
    browser.maximize_window()
    browser.get("https://www.saucedemo.com/")
    time.sleep(5)
    browser.find_element(By.ID, value="user-name").send_keys(data['username'])
    browser.find_element(By.ID, value="password").send_keys(data['password'])
    browser.find_element(By.ID, value="login-button").click()
    time.sleep(5)
    browser.quit()













