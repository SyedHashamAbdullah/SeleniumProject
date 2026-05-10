import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.print_page_options import PrintOptions

browser = webdriver.Firefox()
browser.get('https://proleed.academy/exercises/selenium/automation-practice-form-with-radio-button-check-boxes-and-drop-down.php')
browser.maximize_window()
time.sleep(3)
browser.execute_script("window.scrollTo(0, document.body.Height);")
checkboxes = browser.find_elements(By.XPATH,value="//input[@type='checkbox']")
for checkbox in checkboxes:
    checkbox.send_keys(Keys.SPACE)

Check_count =0

for checkbox in checkboxes:
    if checkbox.is_selected():
        Check_count +=1

Expected_check_count =5

if Check_count == Expected_check_count:
    print("Checkbox Count is verified")
else:
    print("Checkbox Count is not Matched")
time.sleep(3)




#browser.find_element(By.XPATH,value="(//div[@class='fs-checkbox-flag'])[2]").click()
#time.sleep(3)
#browser.find_element(By.XPATH,value="(//div[@class='fs-checkbox-flag'])[2]").click()
time.sleep(3)
browser.close()