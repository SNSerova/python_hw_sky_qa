from selenium import webdriver
from selenium.webdriver.common.by import By

# Работа с текстовым полем и кнопкой

def test_form_submission():
    driver = webdriver.Chrome()

    driver.get("https://httpbin.qa-territory.online/forms/post")

    url_before = driver.current_url

    name_field = driver.find_element(By.NAME, "custname")
    name_field.send_keys("Светлана")

    submit_button = driver.find_element(By.XPATH, "//button[text()='Submit']").click()

    assert driver.current_url != url_before

    driver.quit()
