"""
Login Dialog
============
Page Object for the Bootstrap modal login dialog.
The modal is triggered by clicking the "Log in" link in the navbar.
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginDialog(BasePage):
    # ------------------------------------------------------------------
    # Selectors
    # ------------------------------------------------------------------

    MODAL           = "#logInModal"
    MODAL_OPEN      = "#logInModal.show"
    USERNAME_INPUT  = "#loginusername"
    PASSWORD_INPUT  = "#loginpassword"
    LOGIN_BUTTON    = "#logInModal button:has-text('Log in')"
    CLOSE_BUTTON    = "#logInModal .btn-secondary"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ------------------------------------------------------------------
    # Dialog lifecycle
    # ------------------------------------------------------------------

    def wait_for_open(self, timeout: int = 8_000) -> None:
        """Wait until the modal is fully visible."""
        self.wait_for_visible(self.MODAL_OPEN, timeout=timeout)

    def close(self) -> None:
        """Dismiss the modal with the Close button."""
        self.page.locator(self.CLOSE_BUTTON).click()
        self.wait_for_hidden(self.MODAL_OPEN)

    # ------------------------------------------------------------------
    # Field helpers
    # ------------------------------------------------------------------

    def fill_username(self, username: str) -> None:
        self.page.locator(self.USERNAME_INPUT).fill(username)

    def fill_password(self, password: str) -> None:
        self.page.locator(self.PASSWORD_INPUT).fill(password)

    def click_login(self) -> None:
        self.page.locator(self.LOGIN_BUTTON).click()

    # ------------------------------------------------------------------
    # High-level action
    # ------------------------------------------------------------------

    def login(self, username: str, password: str) -> None:
        """
        Wait for the dialog to open, enter credentials, and submit.
        The caller is responsible for waiting on a post-login condition
        (e.g. the welcome label appearing).
        """
        self.wait_for_open()
        self.fill_username(username)
        self.fill_password(password)
        self.click_login()
        # Wait for the modal to close before returning
        self.wait_for_hidden(self.MODAL_OPEN, timeout=10_000)
