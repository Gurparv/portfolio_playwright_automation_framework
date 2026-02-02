from playwright.sync_api import Playwright,expect
from src.base_class.fixtures import *
from src.pages.login_page import LoginPage
from src.pages.inventory_page import Inventory

def test_valid_login(setup_page):
    page = setup_page
    logging.debug("Navigating to the Login page url")
    page.goto("https://www.saucedemo.com/")
    logging.debug("Instantiating LoginPage")
    login_page = LoginPage(page)
    login_page.provide_username("standard_user")
    login_page.provide_password("secret_sauce")
    login_page.click_submit()
    my_test_data = ['Sauce Labs Bolt T-Shirt', 'Sauce Labs Onesie']
    logging.debug("Instantiating InventoryPage")
    inventory_page = Inventory(page)
    logging.debug("Sending list of products to select on Inventory page.")
    inventory_page.select_products(my_test_data)
    inventory_page.click_cart_link()

    cart_items =inventory_page.get_selected_cart_items()
    logging.debug("Verifying -> if same number of products are selected which were asked in testcase.")
    assert len(cart_items) == len(my_test_data)
    logging.debug("Verifying -> if correct items are added to cart")
    for item in cart_items:
        assert item in my_test_data
    page.get_by_role("button",name='Checkout').click()
    logging.debug("Verifying -> the user is navigated to correct url.")
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")