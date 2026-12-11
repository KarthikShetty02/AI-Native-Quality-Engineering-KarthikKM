# Runbook

## Local setup
Create a virtual environment, install `requirements.txt`, install Playwright Chromium and start `mock_app/server.py`.

## Troubleshooting
- Connection refused: verify the mock server is running and `BASE_URL` is correct.
- Browser missing: run `python -m playwright install chromium`.
- Import errors: activate the virtual environment and reinstall requirements.
- Failing assertion: inspect response body and `reports/`; do not weaken assertions without validating expected behavior.

## Evidence
Run pytest with `--junitxml=reports/junit.xml`. UI failures should retain screenshots/traces. Generated evidence is ignored by Git by default.
