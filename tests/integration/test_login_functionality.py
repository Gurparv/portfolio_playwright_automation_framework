from src.base_class.fixtures import *
from src.pages.login_page import LoginPage
import logging

def test_valid_login(setup_page):
    page = setup_page
    logging.debug("Navigating to the Login Page.")
    page.goto("https://www.saucedemo.com/")
    logging.debug("Instantiating LoginPage")
    login_page = LoginPage(page)
    login_page.provide_username("standard_user")
    login_page.provide_password("secret_sauce")
    login_page.click_submit()
    url = page.url
    logging.debug("Verifying -> if the login page is successful")
    assert url == "https://www.saucedemo.com/Inventory.html"
