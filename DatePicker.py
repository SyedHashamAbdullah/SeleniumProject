import time
from time import sleep
from datetime import datetime, timedelta

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.maximize_window()
url = "https://www.globalsqa.com/demo-site/datepicker/#Simple%20Date%20Picker"
browser.get(url)

browser.find_element(By.XPATH,value="//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//a[@class='close_img']").click()
#move in to Iframe
frameLo = browser.find_element(By.XPATH,value="//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//iframe[@class='demo-frame']")

browser.switch_to.frame(frameLo)
sleep(5)

browser.find_element(By.CSS_SELECTOR,value="#datepicker").click()
sleep(5)

current_date = datetime.now()   # for current date
sleep(5)
next_date = current_date + timedelta(days=7)  #for current date +1 and for old dates -1 or -7

formated_date = next_date.strftime("%m/%d/%y")

browser.find_element(By.ID,value="datepicker").send_keys(formated_date + Keys.TAB)
time.sleep(5)

browser.quit()
















