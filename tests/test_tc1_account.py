"""
Test Case 1 - Account Management
=================================
Steps from Test_Plan.txt:
  1. Navigate to https://www.demoblaze.com/cart.html
  2. Create a new account  (unique username per run to avoid conflicts)
  3. Log into the new account
  4. Assert the user is logged in
  5. Log out
  6. Assert the user is logged out
"""

import time
import pytest
from playwright.sync_api import Page

from pages.home_page import HomePage
from pages.login_dialog import LoginDialog
from pages.signup_dialog import SignupDialog


def _unique_credentials():
    """Return a (username, password) pair that is unique to this test run."""
    ts = int(time.time())
    return f"testuser_{ts}", "password"


@pytest.mark.tc1
class TestAccountManagement:
    """TC1: Create account -> login -> assert logged in -> logout -> assert logged out."""

    def test_create_account_login_and_logout(self, page: Page) -> None:
        home   = HomePage(page)
        signup = SignupDialog(page)
        login  = LoginDialog(page)

        username, password = _unique_credentials()

        # ----------------------------------------------------------------
        # Step 1: Navigate to the cart page (starting URL per test plan)
        # ----------------------------------------------------------------
        page.goto("https://www.demoblaze.com/cart.html", wait_until="load")

        # ----------------------------------------------------------------
        # Step 2: Create a new account with a unique username
        # ----------------------------------------------------------------
        home.goto()
        home.click_signup()

        alert_msg = signup.signup(username, password)
        assert alert_msg == "Sign up successful.", (
            f"Expected 'Sign up successful.' but got: '{alert_msg}'"
        )

        # ----------------------------------------------------------------
        # Step 3: Log into the new account
        # ----------------------------------------------------------------
        home.goto()
        home.click_login()
        login.login(username, password)

        # ----------------------------------------------------------------
        # Step 4: Assert the user is logged in
        # ----------------------------------------------------------------
        assert home.is_logged_in(), (
            "Expected the welcome label to be visible after login, but it was not."
        )
        welcome_text = home.get_welcome_text()
        assert username in welcome_text or "Welcome" in welcome_text, (
            f"Welcome text does not reference the logged-in user: '{welcome_text}'"
        )

        # ----------------------------------------------------------------
        # Step 5: Log out
        # ----------------------------------------------------------------
        home.click_logout()

        # ----------------------------------------------------------------
        # Step 6: Assert the user is logged out
        # ----------------------------------------------------------------
        assert home.is_logged_out(), (
            "Expected the Log in link to be visible after logout, but it was not."
        )
