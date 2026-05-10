import time
from os import times_result

from selenium import webdriver
driver = webdriver.Chrome()

viewports = [(1024,760),(760,1024),(375,667),(414,896)]
driver.get('https://www.google.com/')

try:
    for width,height in viewports:
        driver.set_window_size(width,height)
        time.sleep(5)


finally:
    driver.close()


