from playwright.sync_api import Page
import logging

class LoginPage:
    def __init__(self,page):
        self.page = page
        self.username = self.page.get_by_placeholder("Username")
        self.password = self.page.get_by_placeholder("Password")
        self.button = self.page.get_by_role("button",name="Login")

    def provide_username(self, username):
        logging.debug(f"Providing username: {username}")
        self.username.fill(username)

    def provide_password(self, password):
        logging.debug(f"Providing password: {password}")
        self.password.fill(password)

    def click_submit(self):
        logging.debug("Clicking Submit Button.")
        self.button.click()