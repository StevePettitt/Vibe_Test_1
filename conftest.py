"""
conftest.py
===========
Pytest configuration and shared fixtures for the demoblaze.com test suite.

Uses the ``pytest-playwright`` plugin which automatically provides the
``playwright``, ``browser``, ``browser_context``, and ``page`` fixtures.
The fixtures below configure those for this project's needs.
"""

import pytest

# ---------------------------------------------------------------------------
# Constants available to all tests
# ---------------------------------------------------------------------------

BASE_URL = "https://www.demoblaze.com"

# Demo-site credentials (defined in Test_Plan.txt — NOT real credentials)
TEST_USERNAME = "steve.pettitt@outlook.com"
TEST_PASSWORD = "password"

# Fictional order data used in Test Case 3 (NOT real card details)
ORDER_DATA = {
    "name":    "Test User",
    "country": "United Kingdom",
    "city":    "London",
    "card":    "1234567890123456",   # fictional card number for demo site
    "month":   "12",
    "year":    "2026",
}


# ---------------------------------------------------------------------------
# pytest-playwright browser / context configuration
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def browser_type_launch_args():
    """Run Chromium in headless mode with a small slow-mo for stability."""
    return {
        "headless": True,
        "slow_mo": 100,         # ms between actions — reduces flakiness
    }


@pytest.fixture(scope="session")
def browser_context_args():
    """Standard 1280×720 viewport for all tests."""
    return {
        "viewport": {"width": 1280, "height": 720},
    }


# ---------------------------------------------------------------------------
# Custom markers
# ---------------------------------------------------------------------------

def pytest_configure(config):
    config.addinivalue_line("markers", "tc1: Test Case 1 — Account management")
    config.addinivalue_line("markers", "tc2: Test Case 2 — Cart operations")
    config.addinivalue_line("markers", "tc3: Test Case 3 — Purchase flow")
