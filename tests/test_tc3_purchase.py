"""
Test Case 3 — Purchase Flow
============================
Steps from Test_Plan.txt:
  1. Login
  2. Select a product and add it to the cart
  3. View the cart — assert that the selected product is in the cart
  4. Make a purchase — assert that the purchase was successful
     (and that the cart is empty afterwards)

NOTE: All order details (name, card number, etc.) are entirely fictional
and are used solely for interacting with the demo site.
"""

import pytest
from playwright.sync_api import Page

from conftest import TEST_USERNAME, TEST_PASSWORD, ORDER_DATA
from pages.home_page import HomePage
from pages.login_dialog import LoginDialog
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.order_dialog import OrderDialog


@pytest.mark.tc3
class TestPurchaseFlow:
    """TC3: Login → add product → verify cart → purchase → verify success."""

    def test_purchase_product(self, page: Page) -> None:
        home    = HomePage(page)
        login   = LoginDialog(page)
        product = ProductPage(page)
        cart    = CartPage(page)
        order   = OrderDialog(page)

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
        # Step 4: Place the order — fill form and purchase
        # ----------------------------------------------------------------
        cart.click_place_order()
        order.fill_order_details(**ORDER_DATA)
        order.click_purchase()

        # Assert the SweetAlert confirmation dialog appears
        assert order.is_purchase_successful(), (
            "Purchase confirmation dialog was not displayed — purchase may have failed."
        )

        confirmation_text = order.get_confirmation_text()
        assert confirmation_text, (
            "Confirmation dialog body was empty — expected order ID and amount."
        )

        # ----------------------------------------------------------------
        # Dismiss confirmation and verify the cart is now empty
        # ----------------------------------------------------------------
        order.click_ok()

        cart.goto()
        assert cart.is_cart_empty(), (
            "Expected the cart to be empty after a completed purchase, but items remain."
        )
