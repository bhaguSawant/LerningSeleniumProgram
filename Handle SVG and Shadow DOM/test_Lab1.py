import time
from enum import verify
from tokenize import String

import pytest
import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element_value


@pytest.mark.smoke
@allure.title("Verify the search field is SVG ")
@allure.description("TC 01 -First Test case handle search field")
def test_flipkart_search_field():
    driver = webdriver.Chrome()
    driver.get("https://www.flipkart.com/")
    driver.maximize_window()

    search_input = driver.find_element(By.NAME,"q")
    search_input.send_keys("Samsung z fold 6")
    svg_list = driver.find_elements(By.XPATH,"//[local-name()='svg']")
    svg_list[0].click()
    time.sleep(5)

    allure.attach(driver.get_screenshot_as_png(),name="login-screenshot",attachment_type=AttachmentType.PNG)
    driver.quit()






