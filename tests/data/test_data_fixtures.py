from src.data_quality import required_fields_present, unique_values

def test_synthetic_member_has_required_fields():
    member = {"member_id": "demo-001", "status": "ACTIVE", "plan": "SYNTHETIC-BASIC"}
    assert required_fields_present(member, ["member_id", "status", "plan"]) == []

def test_member_ids_are_unique_in_fixture():
    ids = ["demo-001", "demo-002", "demo-003"]
    assert unique_values(ids)
