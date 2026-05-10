import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.maximize_window()
url = "https://the-internet.herokuapp.com/drag_and_drop"
browser.get(url)

source_element = browser.find_element(By.ID,value="column-a")
destination_element = browser.find_element(By.ID,value="column-b")

actions = ActionChains(browser)

actions.drag_and_drop(source_element,destination_element).perform()
time.sleep(5)


browser.quit()






