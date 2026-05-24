"""
Sign Up Dialog
==============
Page Object for the Bootstrap modal sign-up dialog.
The modal is triggered by clicking the "Sign up" link in the navbar.

The site shows a browser ``alert()`` after submission:
  - Success : "Sign up successful."
  - Duplicate: "This user already exist."
Both are automatically accepted by this page object.
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class SignupDialog(BasePage):
    # ------------------------------------------------------------------
    # Selectors
    # ------------------------------------------------------------------

    MODAL           = "#signInModal"
    MODAL_OPEN      = "#signInModal.show"
    USERNAME_INPUT  = "#sign-username"
    PASSWORD_INPUT  = "#sign-password"
    SIGNUP_BUTTON   = "#signInModal button:has-text('Sign up')"
    CLOSE_BUTTON    = "#signInModal .btn-secondary"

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

    def click_signup(self) -> None:
        self.page.locator(self.SIGNUP_BUTTON).click()

    # ------------------------------------------------------------------
    # High-level action
    # ------------------------------------------------------------------

    def signup(self, username: str, password: str) -> str:
        """
        Wait for the dialog, enter credentials, submit, and accept the
        browser alert.  Returns the alert message text so the caller can
        assert on 'Sign up successful.' vs 'This user already exist.'
        """
        self.wait_for_open()
        self.fill_username(username)
        self.fill_password(password)

        alert_message: list[str] = []

        def _handle_dialog(dialog) -> None:
            alert_message.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", _handle_dialog)
        self.click_signup()

        # Give the server call time to respond and the alert to fire
        self.page.wait_for_timeout(2_000)
        return alert_message[0] if alert_message else ""
