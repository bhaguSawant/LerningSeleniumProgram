import time

import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.mark.smoke
@allure.title("Check Login functionlality with data driven")
@allure.description("TC:01 Register Into VWO.com")

def test_login_functionality():
    driver = webdriver.Chrome
    driver.get("https://app.vwo.com/#/login")
    driver.maximize_window()

    driver.find_element(By.LINK_TEXT,"Start a free trial").click()
    time.sleep(2)

    driver.find_element(By.XPATH,"//input[@id='page-v1-step1-email']").send_keys("test123@gmail.com")
    driver.find_element(By.XPATH,"//input[@id='page-462cu-gdpr-consent-checkbox']").click()

    driver.find_element(By.XPATH,"//button[contains(text(),'Create a Free Trial Account')]").click()
    time.sleep(2)

