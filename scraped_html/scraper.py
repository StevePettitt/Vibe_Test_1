"""
HTML Scraper for demoblaze.com
================================
Saves fully-rendered HTML (post-JavaScript) for every key page and modal.

WHY networkidle is NOT used
----------------------------
demoblaze.com continuously polls its back-end API, so the network never
becomes idle and Playwright would hang indefinitely.  Instead we wait for
the "load" event (all initial resources fetched) then allow a short fixed
delay for dynamic content to render.

Output
------
scraped_html/
    index.html              Home / product listing
    cart.html               Shopping cart
    prod_1.html … prod_15.html   All 15 individual product pages
    modal_login.html        Log In modal (open)
    modal_signup.html       Sign Up modal (open)
    modal_contact.html      Contact modal (open)
    modal_about.html        About Us modal (open)

Usage
-----
    pip install playwright
    playwright install chromium
    python scraper.py
"""

import os
from playwright.sync_api import sync_playwright, Page, TimeoutError as PWTimeout

BASE_URL   = "https://www.demoblaze.com"
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# Pages to scrape  (filename, url)
# --------------------------------------------------------------------------
STATIC_PAGES = [
    ("index.html", f"{BASE_URL}/index.html"),
    ("cart.html",  f"{BASE_URL}/cart.html"),
]

PRODUCT_PAGES = [
    (f"prod_{i}.html", f"{BASE_URL}/prod.html?idp_={i}")
    for i in range(1, 16)          # products 1 – 15
]

# --------------------------------------------------------------------------
# Modals  (filename, trigger_selector, modal_selector)
# --------------------------------------------------------------------------
MODALS = [
    ("modal_login.html",   "#login2",       "#logInModal"),
    ("modal_signup.html",  "#signin2",      "#signInModal"),
    ("modal_contact.html", "#navbarExample a[onclick*='contact']", "#exampleModal"),
    ("modal_about.html",   "#videoButton",  "#videoModal"),
]


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def goto(page: Page, url: str, settle_ms: int = 1_500) -> None:
    """
    Navigate to ``url``, wait for the load event, then pause ``settle_ms``
    milliseconds so dynamically rendered content (product cards, etc.) can
    appear.  Deliberately avoids networkidle — demoblaze polls continuously.
    """
    page.goto(url, wait_until="load", timeout=30_000)
    page.wait_for_timeout(settle_ms)


def save(filename: str, html: str) -> str:
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    return path


def scrape_page(page: Page, filename: str, url: str) -> None:
    print(f"  [{filename}]  {url}")
    goto(page, url)
    save(filename, page.content())
    print(f"    ✓ saved")


def scrape_modal(
    page: Page,
    filename: str,
    trigger: str,
    modal: str,
) -> None:
    """
    Navigate to the home page, open the modal, capture HTML, then close it.
    """
    print(f"  [{filename}]  modal → {modal}")
    goto(page, f"{BASE_URL}/index.html")

    try:
        page.locator(trigger).click(timeout=8_000)
        # Wait until Bootstrap adds the .show class to the modal backdrop/dialog
        page.wait_for_selector(f"{modal}.show", timeout=8_000)
        page.wait_for_timeout(500)          # short pause for animation to finish
        save(filename, page.content())
        print(f"    ✓ saved")

        # Close the modal so the next iteration starts clean
        page.keyboard.press("Escape")
        page.wait_for_timeout(500)

    except PWTimeout:
        print(f"    ✗ TIMED OUT waiting for {modal} — skipping")


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page    = context.new_page()

        # -- Static pages --------------------------------------------------
        print("\n=== Static pages ===")
        for filename, url in STATIC_PAGES:
            scrape_page(page, filename, url)

        # -- Product pages -------------------------------------------------
        print("\n=== Product pages (1-15) ===")
        for filename, url in PRODUCT_PAGES:
            scrape_page(page, filename, url)

        # -- Modals --------------------------------------------------------
        print("\n=== Modals ===")
        for filename, trigger, modal in MODALS:
            scrape_modal(page, filename, trigger, modal)

        browser.close()

    print(f"\nDone — files saved to: {OUTPUT_DIR}\n")


if __name__ == "__main__":
    main()
