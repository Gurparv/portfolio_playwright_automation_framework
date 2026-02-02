from src.base_class.fixtures import setup_api_context
import logging

def test_login_page_online_status(setup_api_context):
    api = setup_api_context
    logging.debug("Getting status of the webpage")
    page_online_status = api.get(url="https://www.saucedemo.com/").status
    logging.debug("Verify -> if the page is online...")
    assert page_online_status == 200

