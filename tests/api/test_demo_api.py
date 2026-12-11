import requests

def test_health_endpoint(base_url):
    response = requests.get(f"{base_url}/health", timeout=5)
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_synthetic_member_contract(base_url):
    response = requests.get(f"{base_url}/api/members/demo-001", timeout=5)
    assert response.status_code == 200
    payload = response.json()
    assert set(payload) == {"member_id", "status", "plan"}
    assert payload["member_id"] == "demo-001"
    assert payload["status"] == "ACTIVE"

def test_unknown_member_returns_safe_error(base_url):
    response = requests.get(f"{base_url}/api/members/unknown", timeout=5)
    assert response.status_code == 404
    assert response.json() == {"error": "not_found"}
