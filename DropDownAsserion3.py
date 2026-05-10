from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Firefox()
driver.maximize_window()
Login_url = "https://the-internet.herokuapp.com/dropdown"
driver.get(Login_url)

dropdown_element = driver.find_element(By.ID,value="dropdown")
target_value = "Option 3"
select = Select(dropdown_element)

for option in select.options:
    if option.text == target_value:
        option.click()
        print(f"Selected option is {target_value}")
        break

    else:
        print(f"Option '{target_value}' is not found ")

driver.close()

# How to interact by dropdown
# How to use select Class
# How to Count the Dropdown values
# Loop the dropdown values and if the desire values found select that value