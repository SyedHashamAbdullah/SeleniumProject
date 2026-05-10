import datetime
import time
from time import sleep
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

browser = webdriver.Firefox()
url = "https://demo.automationtesting.in/Datepicker.html"
browser.maximize_window()
browser.get(url)
browser.find_element(By.ID,value="datepicker2").click()
sleep(5)

# Different ways to handle date and time

current_date = datetime.now()
print(current_date)

next_day = current_date + timedelta(days=1)
print(next_day)

Day_only = (str(next_day.day))
print(Day_only)

Current_month = datetime.now().month
print(Current_month)

Current_year = current_date.year  # datetime.now().year
print(Current_year)

next_month = (Current_month % 12) +1
print(next_month)

next_month_year = f"{next_month}/{Current_year}"

Month_Dropdown = browser.find_element(By.CSS_SELECTOR,value="select[title='Change the month']")
select = Select(Month_Dropdown)

select.select_by_value(str(next_month_year))
time.sleep(5)

Year_Dropdown = browser.find_element(By.CSS_SELECTOR,value="select[title='Change the year']")

select = Select(Year_Dropdown)
select.select_by_visible_text("2025")

browser.find_element(By.LINK_TEXT,Day_only).click()  #day_only has current date +1 so it will select 7 buz today is 6 sep
time.sleep(5)
browser.quit()






















