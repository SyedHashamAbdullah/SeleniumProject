from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Firefox()
driver.maximize_window()
Login_url = "https://the-internet.herokuapp.com/dropdown"
driver.get(Login_url)

dropdown_element = driver.find_element(By.ID,value="dropdown")
select = Select(dropdown_element)

#3 ways to select dropdow n values
#1 select the value by visible tax
#2 select the value by index
#3 select the option by using a value

#select.select_by_visible_text("Option 2")
#select.select_by_index(2)
select.select_by_value("2")


driver.close()