import os
import pytest
from playwright.sync_api import sync_playwright

@pytest.mark.ui
@pytest.mark.skipif(
    os.getenv("RUN_UI_DEMO") != "1",
    reason="Set RUN_UI_DEMO=1 and provide a UI app before running browser tests."
)
def test_placeholder_ui_smoke():
    # Replace with reviewed user journey tests against your test environment.
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(os.getenv("UI_BASE_URL", "http://127.0.0.1:3000"))
        assert page.title()
        browser.close()
