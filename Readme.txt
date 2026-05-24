###############################################################################
###############################################################################
Vibe-coded Playwright test suite for Playwright/Python
Steve Pettitt May 2026
###############################################################################
###############################################################################


This folder contains:
Scraped HTML for the webpages
Page object model
Framework 
Tests - I specified three fairly vanilla tests

All tests run on the following website: https://www.demoblaze.com/

https://www.demoblaze.com/
Install Playwright and Python
From CLI > cd Project2 folder
pip install -r requirements.txt
playwright install chromium
pytest                        # run all 3 tests
pytest -m tc1                 # run just Test Case 1
