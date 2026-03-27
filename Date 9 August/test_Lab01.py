from selenium import webdriver
import time

def test_open_vwologin():
    driver = webdriver.Chrome()    #Launch the browser
    driver.get("https://app.vwo.com/#/login")    #Go to the website
    #Session Id
    print(driver.session_id)   #printing session id in terminal
    assert driver.title =="Login - VWO"   #assert use for validate the titile of website
    time.sleep(3)    # sleep for 3 sec