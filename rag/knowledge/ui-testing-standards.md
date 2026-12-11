# UI testing standards

UI tests use Playwright and must locate elements by role, label or data-testid instead of CSS position or XPath.
Each test covers one user journey and starts from a fresh browser context so tests stay independent.
Use auto-waiting assertions such as expect(...).to_have_text instead of fixed sleeps, which cause flaky tests.
Capture a screenshot and a Playwright trace on failure and keep them as test evidence.
Validation messages, empty states and error banners must be tested, not only the happy path.
Simulate API outages with network routing to check that the page shows a friendly error message.
