"""UI tests for the synthetic Member Lookup page.

Uses the pytest-playwright `page` fixture. The mock server is started
automatically by tests/conftest.py.
"""
import re

import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.ui


def open_lookup(page: Page, base_url: str):
    page.goto(f"{base_url}/")
    expect(page.get_by_role("heading", name="Member Lookup")).to_be_visible()


def search(page: Page, member_id: str):
    page.get_by_label("Member ID").fill(member_id)
    page.get_by_role("button", name="Look up").click()


def test_ui_01_page_loads(page: Page, base_url):
    """TC-UI-01: Lookup page loads with its form controls."""
    open_lookup(page, base_url)
    expect(page).to_have_title("Member Lookup (Synthetic Demo)")
    expect(page.get_by_label("Member ID")).to_be_visible()
    expect(page.get_by_role("button", name="Look up")).to_be_enabled()
    expect(page.locator("#result")).to_be_hidden()


def test_ui_02_active_member_details(page: Page, base_url):
    """TC-UI-02: Searching an existing active member shows all details."""
    open_lookup(page, base_url)
    search(page, "demo-001")
    expect(page.get_by_test_id("member-id")).to_have_text("demo-001")
    expect(page.get_by_test_id("member-status")).to_have_text("ACTIVE")
    expect(page.get_by_test_id("member-plan")).to_have_text("SYNTHETIC-BASIC")


def test_ui_03_inactive_member_status(page: Page, base_url):
    """TC-UI-03: An inactive member is shown with the INACTIVE status badge."""
    open_lookup(page, base_url)
    search(page, "demo-002")
    status = page.get_by_test_id("member-status")
    expect(status).to_have_text("INACTIVE")
    expect(status).to_have_class(re.compile(r"\bINACTIVE\b"))


def test_ui_04_unknown_member_message(page: Page, base_url):
    """TC-UI-04: An unknown ID shows a safe not-found message and no details."""
    open_lookup(page, base_url)
    search(page, "unknown-999")
    expect(page.get_by_role("alert")).to_have_text("Member not found.")
    expect(page.locator("#result")).to_be_hidden()


def test_ui_05_empty_input_validation(page: Page, base_url):
    """TC-UI-05: Submitting an empty ID shows validation and makes no API call."""
    open_lookup(page, base_url)
    api_calls = []
    page.on("request", lambda r: api_calls.append(r.url) if "/api/members/" in r.url else None)
    search(page, "   ")
    expect(page.get_by_role("alert")).to_have_text("Please enter a member ID.")
    assert api_calls == []


def test_ui_06_new_search_replaces_previous_result(page: Page, base_url):
    """TC-UI-06: A second search replaces the first result; a failed one hides it."""
    open_lookup(page, base_url)
    search(page, "demo-001")
    expect(page.get_by_test_id("member-id")).to_have_text("demo-001")
    search(page, "demo-003")
    expect(page.get_by_test_id("member-id")).to_have_text("demo-003")
    search(page, "unknown-999")
    expect(page.locator("#result")).to_be_hidden()


def test_ui_07_api_outage_message(page: Page, base_url):
    """TC-UI-07: If the API fails, the user sees a friendly error, not a crash."""
    open_lookup(page, base_url)
    page.route("**/api/members/**", lambda route: route.fulfill(status=500, body="{}"))
    search(page, "demo-001")
    expect(page.get_by_role("alert")).to_have_text("Service unavailable. Please try again.")
    expect(page.locator("#result")).to_be_hidden()
