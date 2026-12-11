# Mabl Integration Notes

This repository provides an integration boundary, not a preconfigured connection to your Mabl tenant.

Before implementation:
1. Confirm the Mabl API capability and endpoint in current official documentation.
2. Confirm the workspace/environment permissions with your Mabl administrator.
3. Choose the approved authentication mechanism.
4. Add credentials to GitHub Actions secrets or your approved vault.
5. Define which metadata may be exported (journey, environment, run status, timestamps, report URL).
6. Never export secrets, user PII or production payloads into Git artifacts.

The adapter in `src/integrations/mabl/client.py` deliberately raises `NotImplementedError` until the tenant-specific contract is confirmed. This prevents false assumptions about endpoints or response formats.
