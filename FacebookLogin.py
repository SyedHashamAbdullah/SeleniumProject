from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By



browser = webdriver.Firefox()
browser.get('https://facebook.com')
browser.maximize_window()

login = "s_hasham62@hotmail.com"
password = "12345"
sleep(5)
browser.find_element(By.ID,value="email").send_keys(login)
browser.find_element(By.NAME,value="pass").send_keys(password)
browser.find_element(By.NAME,value="login").click()
sleep(10)

#browser.quit()
