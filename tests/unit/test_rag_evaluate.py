import json

from rag.evaluate import DEFAULT_DATASET, evaluate, load_dataset, main


def test_dataset_is_valid():
    dataset = load_dataset(DEFAULT_DATASET)
    ids = [item["id"] for item in dataset]
    assert len(ids) == len(set(ids)), "question IDs must be unique"
    assert any(item["expected_source"] is None for item in dataset), "need out-of-scope questions"
    assert all(item["question"].strip() for item in dataset)


def test_metrics_for_known_answers():
    dataset = [
        {"id": "A", "question": "Where are test credentials and API keys stored?", "expected_source": "test-data-policy.md"},
        {"id": "B", "question": "Recommend a good pizza recipe", "expected_source": None},
    ]
    rows, metrics, gate = evaluate(dataset)
    assert metrics["hit_at_1"] == 1.0
    assert metrics["abstention_accuracy"] == 1.0
    assert all(gate.values())
    assert [r["result"] for r in rows] == ["PASS", "PASS"]


def test_wrong_expectation_is_reported_as_fail():
    dataset = [{"id": "X", "question": "Where are test credentials and API keys stored?", "expected_source": "release-gate.md"}]
    rows, metrics, gate = evaluate(dataset)
    assert rows[0]["result"] == "FAIL"
    assert metrics["hit_at_3"] == 0.0
    assert gate["hit_at_3"] is False


def test_full_evaluation_meets_release_gate_and_writes_reports(tmp_path):
    assert main(["--out-dir", str(tmp_path)]) == 0
    summary = json.loads((tmp_path / "rag-eval-results.json").read_text(encoding="utf-8"))
    assert summary["gate_passed"] is True
    assert (tmp_path / "rag-eval-results.csv").exists()
