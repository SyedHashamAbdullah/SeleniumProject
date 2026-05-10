from pycparser.c_ast import Break
from selenium import webdriver
from selenium.webdriver.common.by import By



browser = webdriver.Firefox()
browser.get('https://cosmocode.io/automation-practice-webtable/')
browser.maximize_window()
browser.execute_script("window.scrollTo(0,700)") #for scroll little bit down we use this

table = browser.find_element(By.ID,value="countries")
rows = table.find_elements(By.TAG_NAME,"tr")
# count total row in table
row_count = len(rows)
print(row_count)
# search any value from table
table_value = "Australiaaaa"
found = False
for row in rows:
    cells = row.find_elements(By.TAG_NAME,"td")
    for cell in cells:
        if table_value in cell.text:  #check text of each cell = table_value which is Australia
            print(f" Found Value '{table_value}'")
            found = True
            break
    if found:
        break
if not found:
    print(f"'{table_value}' not found")





browser.quit()
