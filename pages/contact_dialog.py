"""
Contact Dialog
==============
Page Object for the Contact modal (#exampleModal).
Triggered by the "Contact" link in the navbar.

Fields confirmed from scraped HTML:
  <input id="recipient-email">   Contact Email
  <input id="recipient-name">    Contact Name
  <textarea id="message-text">   Message
  <button onclick="send()">Send message</button>
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class ContactDialog(BasePage):
    # ------------------------------------------------------------------
    # Selectors
    # ------------------------------------------------------------------

    MODAL           = "#exampleModal"
    MODAL_OPEN      = "#exampleModal.show"
    EMAIL_INPUT     = "#recipient-email"
    NAME_INPUT      = "#recipient-name"
    MESSAGE_INPUT   = "#message-text"
    SEND_BUTTON     = "#exampleModal button:has-text('Send message')"
    CLOSE_BUTTON    = "#exampleModal .btn-secondary"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ------------------------------------------------------------------
    # Dialog lifecycle
    # ------------------------------------------------------------------

    def wait_for_open(self, timeout: int = 8_000) -> None:
        self.wait_for_visible(self.MODAL_OPEN, timeout=timeout)

    def close(self) -> None:
        self.page.locator(self.CLOSE_BUTTON).click()
        self.wait_for_hidden(self.MODAL_OPEN)

    # ------------------------------------------------------------------
    # Field helpers
    # ------------------------------------------------------------------

    def fill_email(self, email: str) -> None:
        self.page.locator(self.EMAIL_INPUT).fill(email)

    def fill_name(self, name: str) -> None:
        self.page.locator(self.NAME_INPUT).fill(name)

    def fill_message(self, message: str) -> None:
        self.page.locator(self.MESSAGE_INPUT).fill(message)

    def click_send(self) -> None:
        self.page.locator(self.SEND_BUTTON).click()

    # ------------------------------------------------------------------
    # High-level action
    # ------------------------------------------------------------------

    def send_message(self, email: str, name: str, message: str) -> None:
        """Wait for the dialog, populate all fields, and send."""
        self.wait_for_open()
        self.fill_email(email)
        self.fill_name(name)
        self.fill_message(message)
        self.click_send()
