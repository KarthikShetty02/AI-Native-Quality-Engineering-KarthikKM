# Test data policy

Only synthetic test data or explicitly approved masked data may be used in test environments.
Synthetic member IDs follow the pattern demo-NNN, for example demo-001.
Personal data such as names, emails, phone numbers or health information must never be copied from production into tests.
Test credentials and API keys are stored in environment variables or the CI secret store and are never committed to Git.
Test data is reset before each test run so results are repeatable.
