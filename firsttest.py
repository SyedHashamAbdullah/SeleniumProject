from selenium import webdriver
from selenium.webdriver.support.expected_conditions import title_is

browser = webdriver.Firefox()

browser.get("https://practice.sdetunicorns.com/author/automationbro/")
browser.maximize_window()
title = browser.title
print(title)
assert "automationbro – Practice E-Commerce Site" in title
