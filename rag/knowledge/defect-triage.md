# Defect triage

A failed test is first classified as a product defect, a test script defect, an environment issue or test data issue.
Rerun a failed test once to check for flakiness; a test that passes on rerun is logged as flaky and investigated, not ignored.
Severity is Critical when a core journey is blocked or data is wrong, High when a major feature fails with a workaround, Medium for partial impact and Low for cosmetic issues.
Every defect record includes steps to reproduce, expected result, actual result, environment, build and evidence such as screenshots or logs.
Critical and High defects must be fixed and retested before release.
