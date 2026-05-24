"""
Cart Page
=========
Page Object for the shopping cart page.
URL: https://www.demoblaze.com/cart.html

Confirmed from scraped HTML:
  <tbody id="tbodyid">          -- cart rows injected by API
  <h3 class="panel-title" id="totalp">  -- total price
  <button ... data-target="#orderModal">Place Order</button>
  Each row: td[pic] | td[name] | td[price] | td[<a>Delete</a>]
"""

from typing import List
from playwright.sync_api import Page
from pages.base_page import BasePage


class CartPage(BasePage):
    # ------------------------------------------------------------------
    # Selectors
    # ------------------------------------------------------------------

    CART_BODY       = "#tbodyid"
    CART_ROWS       = "#tbodyid tr"
    DELETE_LINK     = "a:has-text('Delete')"
    PLACE_ORDER_BTN = "button:has-text('Place Order')"
    TOTAL_PRICE     = "#totalp"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def goto(self) -> None:
        self.navigate("cart.html")
        # Cart rows are injected by an API call after the page loads.
        # networkidle is intentionally avoided (site polls continuously).
        self.page.wait_for_load_state("load")
        self.page.wait_for_timeout(2_500)

    # ------------------------------------------------------------------
    # Cart contents
    # ------------------------------------------------------------------

    def get_cart_items(self) -> List[str]:
        """
        Return a list of product names currently in the cart.
        Row structure: [pic, name, price, delete-link]
        """
        rows = self.page.locator(self.CART_ROWS).all()
        names: List[str] = []
        for row in rows:
            cells = row.locator("td").all()
            if len(cells) >= 2:
                name = cells[1].inner_text().strip()
                if name:
                    names.append(name)
        return names

    def get_total_price(self) -> str:
        return self.page.locator(self.TOTAL_PRICE).inner_text().strip()

    def is_cart_empty(self) -> bool:
        """Return True when there are no product rows in the cart table."""
        return self.page.locator(self.CART_ROWS).count() == 0

    # ------------------------------------------------------------------
    # Cart actions
    # ------------------------------------------------------------------

    def delete_first_item(self) -> None:
        """
        Delete the first item and wait for the row to disappear.
        A delete triggers an async API call; we poll the DOM for the
        row count to drop before returning.
        """
        before = self.page.locator(self.CART_ROWS).count()
        self.page.locator(self.DELETE_LINK).first.click()
        self.page.wait_for_function(
            "(expected) => document.querySelectorAll('#tbodyid tr').length < expected",
            arg=before,
            timeout=10_000,
        )

    def delete_all_items(self) -> None:
        """Repeatedly delete items until the cart is empty."""
        while not self.is_cart_empty():
            self.delete_first_item()

    def click_place_order(self) -> None:
        """Open the Place Order modal."""
        self.page.locator(self.PLACE_ORDER_BTN).click()
