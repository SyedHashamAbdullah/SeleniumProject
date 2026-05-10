import time

from selenium import webdriver
from openpyxl import load_workbook
from selenium.webdriver.common.by import By

# load the excel sheet

workbook = load_workbook('datasheet.xlsx')
sheet = workbook.active

browser = webdriver.Firefox()

browser.maximize_window()

# here above we are changing sheet data min row 2 is after header and max row is whole sheet and values only consider data only.
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,values_only=True):  #looping for each row to get user and password
    username = row[0]   #1st column is at index 0 which have username
    password = row[1]   # second column has password on index 1
    browser.get("https://www.saucedemo.com/")
    time.sleep(5)
    browser.find_element(By.ID,value="user-name").send_keys(username)
    browser.find_element(By.ID, value="password").send_keys(password)
    browser.find_element(By.ID, value="login-button").click()
    time.sleep(5)
    browser.find_element(By.XPATH,value="//button[@id='react-burger-menu-btn']").click()
    time.sleep(5)
    browser.find_element(By.XPATH,value="//a[@id='logout_sidebar_link']").click()
    time.sleep(5)
browser.quit()



















