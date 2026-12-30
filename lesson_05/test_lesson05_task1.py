from selenium import webdriver
from selenium.webdriver.common.by import By

# Навигация и проверка URL

BASE_URL = "https://httpbin.qa-territory.online"

def test_navigation():
    driver = webdriver.Chrome()

    driver.get(BASE_URL)

    original_url = driver.current_url

    html_form_link = driver.find_element(By.LINK_TEXT, "HTML Form")
    html_form_link.click()

    expected_url = BASE_URL + "/forms/post"
    assert driver.current_url == expected_url

    driver.back()

    assert driver.current_url == original_url

    driver.quit()
