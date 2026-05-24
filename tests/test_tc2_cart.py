"""
Test Case 2 — Cart Operations
==============================
Steps from Test_Plan.txt:
  1. Login
  2. Select a product and add it to the cart
  3. View the cart — assert that the selected product is in the cart
  4. Delete the product from the cart — assert that the cart is empty
"""

import pytest
from playwright.sync_api import Page

from conftest import TEST_USERNAME, TEST_PASSWORD
from pages.home_page import HomePage
from pages.login_dialog import LoginDialog
from pages.product_page import ProductPage
from pages.cart_page import CartPage


@pytest.mark.tc2
class TestCartOperations:
    """TC2: Login → add product → verify cart → delete → verify empty."""

    def test_add_and_delete_from_cart(self, page: Page) -> None:
        home    = HomePage(page)
        login   = LoginDialog(page)
        product = ProductPage(page)
        cart    = CartPage(page)

        # ----------------------------------------------------------------
        # Step 1: Login
        # ----------------------------------------------------------------
        home.goto()
        home.click_login()
        login.login(TEST_USERNAME, TEST_PASSWORD)

        assert home.is_logged_in(), (
            "Login failed — welcome label not visible."
        )

        # ----------------------------------------------------------------
        # Step 2: Select the first product and add it to the cart
        # ----------------------------------------------------------------
        home.select_first_product()
        product.wait_for_page()
        product_name = product.get_product_name()

        alert_msg = product.add_to_cart()
        assert "Product added" in alert_msg, (
            f"Expected 'Product added' alert, got: '{alert_msg}'"
        )

        # ----------------------------------------------------------------
        # Step 3: View the cart — assert the product is present
        # ----------------------------------------------------------------
        cart.goto()
        cart_items = cart.get_cart_items()

        assert any(product_name in item for item in cart_items), (
            f"Expected '{product_name}' in cart, but cart contains: {cart_items}"
        )

        # ----------------------------------------------------------------
        # Step 4: Delete the product — assert the cart is now empty
        # ----------------------------------------------------------------
        cart.delete_first_item()
        cart.goto()             # reload cart page to confirm server state

        assert cart.is_cart_empty(), (
            "Expected the cart to be empty after deletion, but items remain."
        )
