"""
Order Dialog
============
Page Objects for two related dialogs on the cart page:

1. **Place Order modal** (#orderModal) — collects delivery & payment details.
2. **SweetAlert confirmation** (.sweet-alert) — shown after a successful
   purchase, containing the order ID and total amount.
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class OrderDialog(BasePage):
    # ------------------------------------------------------------------
    # Place Order modal selectors
    # ------------------------------------------------------------------

    ORDER_MODAL         = "#orderModal"
    ORDER_MODAL_OPEN    = "#orderModal.show"
    NAME_INPUT          = "#name"
    COUNTRY_INPUT       = "#country"
    CITY_INPUT          = "#city"
    CARD_INPUT          = "#card"
    MONTH_INPUT         = "#month"
    YEAR_INPUT          = "#year"
    PURCHASE_BTN        = "#orderModal button:has-text('Purchase')"
    ORDER_CLOSE_BTN     = "#orderModal .btn-secondary"

    # ------------------------------------------------------------------
    # SweetAlert confirmation selectors
    # ------------------------------------------------------------------

    CONFIRM_DIALOG      = ".sweet-alert"
    CONFIRM_HEADING     = ".sweet-alert h2"
    CONFIRM_BODY        = ".sweet-alert p"
    CONFIRM_OK_BTN      = ".sweet-alert .confirm"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ------------------------------------------------------------------
    # Place Order modal
    # ------------------------------------------------------------------

    def wait_for_order_modal(self, timeout: int = 8_000) -> None:
        self.wait_for_visible(self.ORDER_MODAL_OPEN, timeout=timeout)

    def fill_order_details(
        self,
        name: str,
        country: str,
        city: str,
        card: str,
        month: str,
        year: str,
    ) -> None:
        """Wait for the Place Order modal and populate all fields."""
        self.wait_for_order_modal()
        self.page.locator(self.NAME_INPUT).fill(name)
        self.page.locator(self.COUNTRY_INPUT).fill(country)
        self.page.locator(self.CITY_INPUT).fill(city)
        self.page.locator(self.CARD_INPUT).fill(card)
        self.page.locator(self.MONTH_INPUT).fill(month)
        self.page.locator(self.YEAR_INPUT).fill(year)

    def click_purchase(self) -> None:
        self.page.locator(self.PURCHASE_BTN).click()

    def close_order_modal(self) -> None:
        self.page.locator(self.ORDER_CLOSE_BTN).click()
        self.wait_for_hidden(self.ORDER_MODAL_OPEN)

    # ------------------------------------------------------------------
    # Purchase confirmation (SweetAlert)
    # ------------------------------------------------------------------

    def wait_for_confirmation(self, timeout: int = 15_000) -> None:
        """Wait until the SweetAlert success dialog is visible."""
        self.wait_for_visible(self.CONFIRM_DIALOG, timeout=timeout)

    def is_purchase_successful(self) -> bool:
        """Return True if the SweetAlert confirmation dialog appears."""
        try:
            self.wait_for_confirmation(timeout=15_000)
            return True
        except Exception:
            return False

    def get_confirmation_text(self) -> str:
        """Return the body text of the confirmation dialog (order ID, amount, etc.)."""
        return self.page.locator(self.CONFIRM_BODY).inner_text().strip()

    def get_confirmation_heading(self) -> str:
        return self.page.locator(self.CONFIRM_HEADING).inner_text().strip()

    def click_ok(self) -> None:
        """Dismiss the confirmation dialog and wait for it to close."""
        self.page.locator(self.CONFIRM_OK_BTN).click()
        self.wait_for_hidden(self.CONFIRM_DIALOG, timeout=8_000)
