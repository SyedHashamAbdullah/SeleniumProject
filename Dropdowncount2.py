from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Firefox()
driver.maximize_window()
Login_url = "https://the-internet.herokuapp.com/dropdown"
driver.get(Login_url)

dropdown_element = driver.find_element(By.ID,value="dropdown")
select = Select(dropdown_element)   #for selection of dropdown
option_count = len(select.options)   #give the length of select option and and put it in option_count

expected_count = 3

if option_count == expected_count:
    print("Test Case Passed, Count is correct")

else:
    print("Test Case Failed ,Count is incorrect")

driver.close()