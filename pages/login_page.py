from .base_page import BasePage
from playwright.sync_api import Page


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Selectors for elements
        self.login_link = 'header a[href="/login"]'
        self.email_input = "#email_address"
        self.password_input = "#password"
        self.submit_button = 'input[name="commit"]'
        self.error_message = '[data-controller="notification"]'
        self.user_menu = ".drawer-side"

    def navigate_to_login(self):
        """Go to login form"""
        self.page.goto("https://v2.soniclemur.com/")
        # Wait and click on «Log In»
        self.wait_for_element(self.login_link)
        self.page.click(self.login_link)

    def login(self, email: str, password: str):
        """Login action with user's credits"""
        # Filling email
        self.page.fill(self.email_input, email)
        # Filling password
        self.page.fill(self.password_input, password)
        # Clicking submit button
        self.page.click(self.submit_button)

    def is_logged_in(self) -> bool:
        """Check if there was a successful login"""
        self.page.wait_for_selector(self.user_menu)
        return self.page.is_visible(self.user_menu)

    def get_error_message(self) -> str:
        """Receive error message"""
        if self.page.is_visible(self.error_message):
            return self.page.is_visible(self.error_message)
        return "Error on login"
