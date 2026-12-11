from src.data_quality import required_fields_present, unique_values

def test_required_fields_present_reports_missing():
    assert required_fields_present({"id": "x"}, ["id", "status"]) == ["status"]

def test_unique_values_true_for_distinct_values():
    assert unique_values(["a", "b", "c"])

def test_unique_values_false_for_duplicates():
    assert not unique_values(["a", "a"])
