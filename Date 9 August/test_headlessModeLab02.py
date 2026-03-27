from  selenium import webdriver
from selenium.webdriver.chrome.options import Options

import time
def test_open_headless_mode():
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")  #Run on headless mode
    #chrome_options.add_argument("--window-size=1920x1080")  #Window size we can check by using options
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://app.vwo.com")
    time.sleep(4)