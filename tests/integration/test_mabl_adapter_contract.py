import pytest
from src.integrations.mabl.client import MablClient

def test_mabl_adapter_requires_credentials(monkeypatch):
    monkeypatch.delenv("MABL_API_KEY", raising=False)
    monkeypatch.delenv("MABL_WORKSPACE_ID", raising=False)
    with pytest.raises(RuntimeError):
        MablClient()
