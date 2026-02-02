import pytest
from playwright.sync_api import Playwright
import logging

@pytest.fixture
def setup_page(playwright: Playwright):
    logging.debug("\n")
    logging.debug("Running Fixture - Setup_Page")
    logging.debug("Launching Headed Browser")
    browser = playwright.chromium.launch(headless=False)
    logging.debug("Launching New Context from Browser")
    contxt = browser.new_context()
    logging.debug("Launching New page from Context")
    page = contxt.new_page()
    logging.debug("Fixture Setup complete")
    logging.debug("Yielding value of Page from fixture")
    yield page
    logging.debug("Running TearDown/Cleanup Code...")
    logging.debug("Closing Page")
    page.close()
    logging.debug("Closing Context")
    contxt.close()
    logging.debug("Closing Browser")
    browser.close()
    logging.debug(" ---- Test completed ---- ")
    logging.debug("\n")

@pytest.fixture
def setup_api_context(playwright: Playwright):
    logging.debug("\n")
    logging.debug("Running Fixture - Setup_api_context")
    logging.debug("Launching API Test Context")
    api_context = playwright.request.new_context()
    logging.debug("Returning API context from Fixture")
    yield api_context
    logging.debug("Running TearDown/Cleanup Code...")
    logging.debug(" ---- Test completed ---- ")
    logging.debug("\n")


