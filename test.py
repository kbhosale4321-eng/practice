'''from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("http://www.google.com")
time.sleep(5)
driver.maximize_window()
driver.find_element(By.NAME,"q").send_keys("python")
driver.find_element(By.NAME,"btnK").click()
results = driver.find_elements(By.CSS_SELECTOR, "h3")

assert len(results) > 0

for result in results[:5]:
    print(result.text)


time.sleep(5)
t=driver.title
print(t)
driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.google.com")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

search_box = wait.until(
    EC.presence_of_element_located((By.NAME, "q"))
)
search_box.send_keys("python")
search_box.send_keys(Keys.ENTER)

# Wait for results
results = wait.until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h3"))
)

print("Search results:")
for r in results[:5]:
    print(r.text)

print("Page title:", driver.title)'''

import requests

API_KEY = "YOUR_API_KEY"        # Replace with your real key
CX = "YOUR_SEARCH_ENGINE_ID"    # Replace with your real search engine id
query = "python"

url = (
    f"https://www.googleapis.com/customsearch/v1?"
    f"key={API_KEY}&cx={CX}&q={query}"
)

response = requests.get(url).json()

if "items" in response:
    for item in response["items"]:
        print(item["title"], "-", item["link"])
else:
    print("No items found or quota may be exceeded.")


