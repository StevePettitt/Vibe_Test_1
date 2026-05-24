"""
Base Page
=========
All page objects inherit from this class.  It wraps the raw Playwright
Page object and exposes convenience helpers used across every page.
"""

from playwright.sync_api import Page, Locator


class BasePage:
    BASE_URL = "https://www.demoblaze.com"

    def __init__(self, page: Page) -> None:
        self.page = page

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def navigate(self, path: str = "") -> None:
        """Navigate to BASE_URL + optional path and wait for the load event.
        networkidle is intentionally avoided: demoblaze polls its API
        continuously so networkidle never fires."""
        url = f"{self.BASE_URL}/{path}" if path else self.BASE_URL
        self.page.goto(url, wait_until="load")

    # ------------------------------------------------------------------
    # Element helpers
    # ------------------------------------------------------------------

    def wait_for_visible(self, selector: str, timeout: int = 10_000) -> Locator:
        """Return a Locator once the element is visible."""
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=timeout)
        return locator

    def wait_for_hidden(self, selector: str, timeout: int = 10_000) -> None:
        """Wait until an element is hidden or detached."""
        self.page.locator(selector).wait_for(state="hidden", timeout=timeout)

    def click(self, selector: str) -> None:
        self.page.locator(selector).click()

    def fill(self, selector: str, value: str) -> None:
        self.page.locator(selector).fill(value)

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()

    def count(self, selector: str) -> int:
        return self.page.locator(selector).count()
