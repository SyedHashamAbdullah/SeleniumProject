from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()

browser.get("https://the-internet.herokuapp.com/nested_frames")
browser.maximize_window()


# Switching to top Frame

browser.switch_to.frame("frame-top")

# Switching to Middle Frame

browser.switch_to.frame("frame-middle")
content = browser.find_element(By.ID,value="content").text
print("Content in middle frame", content)

# Switch to Default Content then print Bottom buz we are in top frame

browser.switch_to.default_content()
browser.switch_to.frame("frame-bottom")
content_bottom = browser.find_element(By.TAG_NAME,value="body").text
print("Content in bottom frame", content_bottom)


#for exit browser we need to come out again

browser.switch_to.default_content()
browser.quit()