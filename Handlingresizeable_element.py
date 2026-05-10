import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.maximize_window()
url = "https://demo.automationtesting.in/Resizable.html"
browser.get(url)

resizeable_element = browser.find_element(By.XPATH,value="//div[@class='ui-resizable-handle ui-resizable-se ui-icon ui-icon-gripsmall-diagonal-se']")
# define initial size of box
initial_element_size = browser.find_element(By.XPATH,value="//div[@id='resizable']")
initial_size = initial_element_size.size
time.sleep(5)
print("initial size:",initial_size)

actions_chain = ActionChains(browser)
actions_chain.click_and_hold(resizeable_element).move_by_offset(100,100).release().perform()
time.sleep(5)

resized_element = initial_element_size.size
print("resized size:",resized_element)

browser.quit()









