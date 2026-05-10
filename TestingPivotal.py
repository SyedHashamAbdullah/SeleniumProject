from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

loginuser = "txtUserName"
password = "txtPwd"
browser = webdriver.Firefox()
browser.get("https://localhost:44371/Main")
browser.maximize_window()
browser.find_element(By.ID,value=loginuser).send_keys("Hasham")
browser.find_element(By.ID,value=password).send_keys("Hasham12")
browser.find_element(By.ID,value="btnSubmit").click()
sleep(7)
browser.find_element(By.ID,value="liParent2").click()
sleep(3)
browser.find_element(By.XPATH,value="//a[@id='21']").click()
sleep(7)
browser.find_element(By.ID,value="txtSearchAsy").send_keys("821")
sleep(2)
browser.find_element(By.ID,value="jobList").click()
sleep(5)
browser.quit()




