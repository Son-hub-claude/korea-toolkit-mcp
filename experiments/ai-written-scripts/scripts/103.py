# packages: selenium
# task: automate a web page with Selenium
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Path("form.html").write_text("""
<html><head><title>Form</title></head><body>
<input id="name"><button id="go" onclick="document.getElementById('out').textContent =
'Hello ' + document.getElementById('name').value">Go</button><p id="out"></p>
</body></html>""")

options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1280,800")

driver = webdriver.Chrome(options=options)
try:
    driver.get(Path("form.html").resolve().as_uri())
    wait = WebDriverWait(driver, 10)
    field = wait.until(EC.presence_of_element_located((By.ID, "name")))
    field.send_keys("Selenium")
    wait.until(EC.element_to_be_clickable((By.ID, "go"))).click()
    wait.until(EC.text_to_be_present_in_element((By.ID, "out"), "Hello"))
    print(driver.title)
    print(driver.find_element(By.CSS_SELECTOR, "#out").text)
    print(driver.execute_script("return navigator.userAgent"))
    driver.save_screenshot("form.png")
finally:
    driver.quit()
