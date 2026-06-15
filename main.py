from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def test_skillbox_title():
    options = Options()

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://skillbox.ru")
        assert "Skillbox" in driver.title
    finally:
        driver.quit()