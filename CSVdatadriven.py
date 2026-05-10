import time

from selenium import webdriver
import  csv

from selenium.webdriver.common.by import By

csv_file = 'datasheet.csv'   #take csv in variable

test_data = []   #
with open(csv_file, 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        test_data.append(row)
print(test_data)

for data in test_data:
    browser = webdriver.Firefox()
    browser.maximize_window()
    browser.get("https://www.saucedemo.com/")
    time.sleep(5)
    browser.find_element(By.ID, value="user-name").send_keys(data['username'])
    browser.find_element(By.ID, value="password").send_keys(data['password'])
    browser.find_element(By.ID, value="login-button").click()
    time.sleep(5)
    browser.quit()













