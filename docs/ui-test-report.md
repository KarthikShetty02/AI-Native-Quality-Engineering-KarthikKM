# UI Test Report – Member Lookup (Synthetic Demo)

## Scope
Browser tests for the Member Lookup page served by `mock_app/server.py` at `/`. The page calls the synthetic API `/api/members/<id>`. Tests are in `tests/ui/test_member_lookup_ui.py` and use Playwright (Chromium, headless) through the pytest-playwright `page` fixture.

## Test cases
| ID | Scenario | Type | Expected result |
|---|---|---|---|
| TC-UI-01 | Page loads | Positive | Title, heading, Member ID field and Look up button are shown; result section hidden |
| TC-UI-02 | Look up active member `demo-001` | Positive | ID, status ACTIVE and plan SYNTHETIC-BASIC are displayed |
| TC-UI-03 | Look up inactive member `demo-002` | Positive | Status INACTIVE shown with the INACTIVE badge style |
| TC-UI-04 | Look up unknown ID | Negative | "Member not found." message; no member details |
| TC-UI-05 | Submit empty / blank ID | Validation | "Please enter a member ID."; no API request is sent |
| TC-UI-06 | Search again after a result | State | New result replaces old; failed search hides old result |
| TC-UI-07 | API returns HTTP 500 | Resilience | "Service unavailable. Please try again."; no member details |

## Design choices
- Locators use role, label and `data-testid`, not CSS position or XPath.
- Each test gets a fresh browser context, so tests are independent.
- Auto-waiting `expect` assertions are used; there are no fixed sleeps.
- TC-UI-07 simulates an outage with Playwright network routing instead of breaking the real server.
- The mock server starts automatically from `tests/conftest.py` when it is not already running.

## Results
- Local verification run (Chromium headless, 11-Dec-2026): **7 passed, 0 failed**.
- Mutation check: changing the "Member not found." message in the app made TC-UI-04 fail as expected, confirming the test detects regressions.
- CI runs these tests on every push. On failure, screenshots and Playwright traces are saved under `reports/playwright` in the `test-evidence` artifact.

## How to run
```bash
python -m playwright install chromium
pytest tests/ui -v
pytest tests/ui -v --headed        # watch the browser
```
