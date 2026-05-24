"""
Home Page
=========
Page Object for the demoblaze.com landing / product-listing page.
URL: https://www.demoblaze.com/index.html
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class HomePage(BasePage):
    # ------------------------------------------------------------------
    # Selectors  (verified against scraped HTML)
    # ------------------------------------------------------------------

    # Navbar
    # NOTE: id="itemc" belongs to the CATEGORY sidebar links, NOT the Home
    # nav item.  The Home link is <a class="nav-link" href="index.html"> (no id).
    NAV_BRAND   = ".navbar-brand"
    NAV_HOME    = "a.nav-link[href='index.html']"   # Home nav link
    NAV_CONTACT = "a[data-target='#exampleModal']"  # Contact modal trigger
    NAV_ABOUT   = "a[data-target='#videoModal']"    # About Us modal trigger
    NAV_CART    = "#cartur"                          # Cart link
    NAV_LOGIN   = "#login2"                          # Log in  (hidden after login)
    NAV_SIGNUP  = "#signin2"                         # Sign up (hidden after login)
    NAV_LOGOUT  = "#logout2"                         # Log out (shown after login)
    NAV_WELCOME = "#nameofuser"                      # Welcome label (shown after login)

    # Category sidebar — onclick="byCat('...')"
    CAT_PHONES   = "a[onclick=\"byCat('phone')\"]"
    CAT_LAPTOPS  = "a[onclick=\"byCat('notebook')\"]"
    CAT_MONITORS = "a[onclick=\"byCat('monitor')\"]"

    # Product grid — cards are inside div#tbodyid on the home page
    PRODUCT_CARDS = "#tbodyid .card"
    PRODUCT_LINKS = ".card-title a.hrefch"   # clickable product title links

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def goto(self) -> None:
        self.navigate("index.html")
        # Products are injected via API after page load.
        # networkidle is intentionally avoided: demoblaze polls continuously.
        self.page.wait_for_selector(self.PRODUCT_CARDS, timeout=15_000)

    # ------------------------------------------------------------------
    # Navbar actions
    # ------------------------------------------------------------------

    def click_login(self) -> None:
        """Open the Log In modal."""
        self.page.locator(self.NAV_LOGIN).click()

    def click_signup(self) -> None:
        """Open the Sign Up modal."""
        self.page.locator(self.NAV_SIGNUP).click()

    def click_logout(self) -> None:
        """Click Log out and wait for the welcome label to disappear."""
        self.page.locator(self.NAV_LOGOUT).click()
        self.wait_for_hidden(self.NAV_WELCOME, timeout=8_000)

    def click_contact(self) -> None:
        """Open the Contact modal."""
        self.page.locator(self.NAV_CONTACT).click()

    def click_about(self) -> None:
        """Open the About Us modal."""
        self.page.locator(self.NAV_ABOUT).click()

    def click_cart(self) -> None:
        """Navigate to the cart page via the navbar link."""
        self.page.locator(self.NAV_CART).click()
        self.page.wait_for_load_state("load")

    # ------------------------------------------------------------------
    # Login state helpers
    # ------------------------------------------------------------------

    def is_logged_in(self) -> bool:
        """Return True when the welcome label is visible and has content."""
        try:
            self.wait_for_visible(self.NAV_WELCOME, timeout=8_000)
            return len(self.page.locator(self.NAV_WELCOME).inner_text().strip()) > 0
        except Exception:
            return False

    def is_logged_out(self) -> bool:
        """Return True when the Log in link is visible again."""
        try:
            self.wait_for_visible(self.NAV_LOGIN, timeout=8_000)
            return self.page.locator(self.NAV_LOGIN).is_visible()
        except Exception:
            return False

    def get_welcome_text(self) -> str:
        """Return the text of the welcome label, e.g. 'Welcome steve'."""
        return self.page.locator(self.NAV_WELCOME).inner_text().strip()

    # ------------------------------------------------------------------
    # Product selection
    # ------------------------------------------------------------------

    def select_first_product(self) -> None:
        """Click the first product card title on the listing page."""
        self.page.locator(self.PRODUCT_LINKS).first.click()
        self.page.wait_for_load_state("load")

    def select_product_by_name(self, name: str) -> None:
        """Click a product card whose title contains ``name``."""
        self.page.locator(f"a:has-text('{name}')").first.click()
        self.page.wait_for_load_state("load")
