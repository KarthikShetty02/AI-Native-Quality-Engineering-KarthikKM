import os

class MablClient:
    """Tenant-specific Mabl adapter boundary.

    Implement only after confirming the currently supported Mabl API contract.
    Credentials are read from the environment and must never be logged.
    """
    def __init__(self):
        self.api_key = os.getenv("MABL_API_KEY")
        self.workspace_id = os.getenv("MABL_WORKSPACE_ID")
        if not self.api_key or not self.workspace_id:
            raise RuntimeError("Set MABL_API_KEY and MABL_WORKSPACE_ID securely.")

    def list_recent_runs(self):
        raise NotImplementedError(
            "Implement using your organization's verified Mabl API contract."
        )
