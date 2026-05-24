"""
Product Page
============
Page Object for an individual product detail page.
URL pattern: https://www.demoblaze.com/prod.html?idp_=<id>

Confirmed from scraped HTML (prod_1.html):
  <h2 class="name">Samsung galaxy s6</h2>
  <h3 class="price-container">$360<small> *includes tax</small></h3>
  <a class="btn btn-success btn-lg" onclick="addToCart(1)">Add to cart</a>
  All content lives inside <div id="tbodyid"> (injected by API after page load).

Clicking "Add to cart" triggers a browser alert("Product added.")
which this page object handles automatically.
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class ProductPage(BasePage):
    # ------------------------------------------------------------------
    # Selectors
    # ------------------------------------------------------------------

    # Product name is an h2 (NOT h3) — confirmed from scraped HTML
    PRODUCT_NAME    = "h2.name"
    PRODUCT_PRICE   = "h3.price-container"
    PRODUCT_DESC    = "#more-information p"
    ADD_TO_CART_BTN = "a.btn-success"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ------------------------------------------------------------------
    # Product information
    # ------------------------------------------------------------------

    def wait_for_page(self) -> None:
        """Wait until the product detail has loaded (name element visible)."""
        self.wait_for_visible(self.PRODUCT_NAME, timeout=20_000)

    def get_product_name(self) -> str:
        """Return the product name, e.g. 'Samsung galaxy s6'."""
        self.wait_for_page()
        return self.page.locator(self.PRODUCT_NAME).inner_text().strip()

    def get_product_price(self) -> str:
        """Return the price string, e.g. '$360'."""
        raw = self.page.locator(self.PRODUCT_PRICE).inner_text()
        return raw.strip().splitlines()[0].strip()

    def get_product_description(self) -> str:
        return self.page.locator(self.PRODUCT_DESC).inner_text().strip()

    # ------------------------------------------------------------------
    # Add to cart
    # ------------------------------------------------------------------

    def add_to_cart(self) -> str:
        """
        Click 'Add to cart', accept the browser alert, and return the
        alert message text (should contain 'Product added').
        """
        alert_message: list = []

        def _handle_dialog(dialog) -> None:
            alert_message.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", _handle_dialog)
        self.page.locator(self.ADD_TO_CART_BTN).click()

        # Allow time for the alert to fire and be accepted
        self.page.wait_for_timeout(2_000)
        return alert_message[0] if alert_message else ""
