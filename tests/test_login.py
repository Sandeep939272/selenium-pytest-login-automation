hhfrom utils.driver_setup import get_driver
from pages.login_page import LoginPage
from config.config import *

def test_login():
    driver=get_driver()
    driver.get(BASE_URL)

    login=LoginPage(driver)
    login.enter_username(v_username)
    login.enter_password(v_password)

    login.click_login()

    assert "logged-in-successfully" in driver.current_url

    driver.quit()

#
def test_invalid_login():
    driver=get_driver()
    driver.get(BASE_URL)
    login=LoginPage(driver)
    login.enter_username(E_username)
    login.enter_password(E_password)
    login.click_login()

def test_empty_fields():
    driver=get_driver()
    driver.get(BASE_URL)
    login=LoginPage(driver)
    login.enter_username(E_username)
    login.enter_password(E_password)
    login.click_login()
    driver.quit()