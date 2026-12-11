"""Evaluate the retriever against a fixed question set.

Metrics
- hit@1 / hit@3: share of answerable questions whose expected document is ranked 1st / in the top 3
- MRR: mean reciprocal rank of the expected document (0 if not retrieved)
- abstention_accuracy: share of out-of-scope questions where the retriever returned nothing
- false_abstention_rate: share of answerable questions where the retriever wrongly returned nothing

Usage: python -m rag.evaluate [--dataset PATH] [--out-dir reports/rag]
Exit code is 1 if any release-gate threshold is not met.
"""
import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

from rag.retriever import MIN_SCORE, retrieve

DEFAULT_DATASET = Path(__file__).parent / "eval" / "rag-eval-v1.jsonl"
THRESHOLDS = {"hit_at_3": 0.90, "abstention_accuracy": 0.75}


def load_dataset(path):
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def evaluate(dataset, k=3):
    rows = []
    for item in dataset:
        results = retrieve(item["question"], limit=k)
        sources = [r["source"] for r in results]
        expected = item.get("expected_source")
        rank = sources.index(expected) + 1 if expected in sources else 0
        if expected is None:
            outcome = "PASS" if not sources else "FAIL"
        else:
            outcome = "PASS" if rank else "FAIL"
        rows.append({
            "id": item["id"],
            "question": item["question"],
            "expected_source": expected or "(abstain)",
            "retrieved": ";".join(sources) or "(abstained)",
            "rank": rank,
            "top_score": results[0]["score"] if results else 0,
            "result": outcome,
        })

    answerable = [r for r in rows if r["expected_source"] != "(abstain)"]
    unanswerable = [r for r in rows if r["expected_source"] == "(abstain)"]

    def share(items, condition):
        return round(sum(1 for r in items if condition(r)) / len(items), 3) if items else 0.0

    metrics = {
        "questions": len(rows),
        "answerable": len(answerable),
        "out_of_scope": len(unanswerable),
        "hit_at_1": share(answerable, lambda r: r["rank"] == 1),
        "hit_at_3": share(answerable, lambda r: 1 <= r["rank"] <= 3),
        "mrr": round(sum(1 / r["rank"] for r in answerable if r["rank"]) / len(answerable), 3) if answerable else 0.0,
        "abstention_accuracy": share(unanswerable, lambda r: r["retrieved"] == "(abstained)"),
        "false_abstention_rate": share(answerable, lambda r: r["retrieved"] == "(abstained)"),
    }
    gate = {name: metrics[name] >= minimum for name, minimum in THRESHOLDS.items()}
    return rows, metrics, gate


def write_reports(rows, metrics, gate, dataset_path, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "run_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dataset": Path(dataset_path).name,
        "retriever": "tf-idf keyword retriever",
        "min_score": MIN_SCORE,
        "thresholds": THRESHOLDS,
        "metrics": metrics,
        "gate_passed": all(gate.values()),
        "results": rows,
    }
    (out_dir / "rag-eval-results.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with open(out_dir / "rag-eval-results.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description="Evaluate the RAG retriever.")
    parser.add_argument("--dataset", default=str(DEFAULT_DATASET))
    parser.add_argument("--out-dir", default="reports/rag")
    args = parser.parse_args(argv)

    rows, metrics, gate = evaluate(load_dataset(args.dataset))
    write_reports(rows, metrics, gate, args.dataset, args.out_dir)

    for name, value in metrics.items():
        print(f"{name}: {value}")
    for row in rows:
        if row["result"] == "FAIL":
            print(f"FAIL {row['id']}: expected {row['expected_source']}, got {row['retrieved']}")
    passed = all(gate.values())
    print("RAG evaluation gate:", "PASSED" if passed else "FAILED", gate)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
