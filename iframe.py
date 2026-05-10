import time

from selenium import webdriver

from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.maximize_window()
browser.get("https://ej2.syncfusion.com/demos/rich-text-editor/iframe/")

# buz there is frame in side frame so we have to deep in side it
iframe = browser.find_element(By.ID,value="iframeEditor_rte-view")
browser.switch_to.frame(iframe)

Text_Editor = browser.find_element(By.ID,value="iframeEditor_rte-edit-view")
Text_Editor.clear()
time.sleep(5)
Text_Editor.send_keys(" This is Selenium with Python Iframe Tutorial ")
time.sleep(10)

# if i want to close browser i need to come back from iframe tag

browser.switch_to.default_content()
Selenium_link = browser.find_element(By.ID,value="next-sample")
Selenium_link.click()
time.sleep(5)
browser.quit()






