# RAG Evaluation

## What is evaluated
The retriever in `rag/retriever.py` searches the markdown knowledge base in `rag/knowledge/` (6 documents on safe testing, API and UI standards, defect triage, release gate and test data policy). It uses TF-IDF style keyword scoring and **abstains** (returns nothing) when the best score is below `MIN_SCORE = 2.0`, so out-of-scope questions are not answered with unrelated documents.

## Dataset
`rag/eval/rag-eval-v1.jsonl`: 19 questions, of which 15 have one expected source document and 4 are out of scope (expected to abstain).

## Metrics and release-gate thresholds
| Metric | Meaning | Threshold | Result |
|---|---|---|---|
| hit@1 | Expected document ranked first | – | 0.933 |
| hit@3 | Expected document in the top 3 | ≥ 0.90 | 1.0 |
| MRR | Mean reciprocal rank of the expected document | – | 0.967 |
| Abstention accuracy | Out-of-scope questions correctly abstained | ≥ 0.75 | 1.0 |
| False abstention rate | Answerable questions wrongly abstained | – | 0.0 |

**Gate result: PASSED**

## Per-question results
| ID | Question | Expected | Retrieved (ranked) | Rank | Result |
|---|---|---|---|---|---|
| Q01 | Which locators should Playwright UI tests use? | ui-testing-standards.md | ui-testing-standards.md | 1 | PASS |
| Q02 | How do I avoid flaky tests caused by fixed sleeps? | ui-testing-standards.md | ui-testing-standards.md;defect-triage.md | 1 | PASS |
| Q03 | What evidence is captured when a browser test fails? | ui-testing-standards.md | defect-triage.md;ui-testing-standards.md | 2 | PASS |
| Q04 | What should an API response assert besides the status code? | api-testing-standards.md | api-testing-standards.md | 1 | PASS |
| Q05 | Which status code should an unauthorized caller receive? | api-testing-standards.md | api-testing-standards.md | 1 | PASS |
| Q06 | How is idempotency checked for write requests? | api-testing-standards.md | api-testing-standards.md | 1 | PASS |
| Q07 | How is defect severity classified as critical or high? | defect-triage.md | defect-triage.md;release-gate.md | 1 | PASS |
| Q08 | What happens when a failed test passes on rerun? | defect-triage.md | defect-triage.md | 1 | PASS |
| Q09 | What details must a defect record include? | defect-triage.md | defect-triage.md | 1 | PASS |
| Q10 | Who makes the final go or no-go release decision? | release-gate.md | release-gate.md | 1 | PASS |
| Q11 | What thresholds must the RAG evaluation meet before release? | release-gate.md | release-gate.md | 1 | PASS |
| Q12 | What is the pattern for synthetic member IDs? | test-data-policy.md | test-data-policy.md | 1 | PASS |
| Q13 | Can personal data from production be copied into tests? | test-data-policy.md | test-data-policy.md | 1 | PASS |
| Q14 | Where are test credentials and API keys stored? | test-data-policy.md | test-data-policy.md | 1 | PASS |
| Q15 | Can automation connect to live payment gateways? | safe-testing.md | safe-testing.md | 1 | PASS |
| Q16 | What is the capital of France? | (abstain) | (abstained) | - | PASS |
| Q17 | Recommend a good pizza recipe | (abstain) | (abstained) | - | PASS |
| Q18 | Who won the football world cup? | (abstain) | (abstained) | - | PASS |
| Q19 | What is the stock price of the company today? | (abstain) | (abstained) | - | PASS |

## Findings
- Q03 ("What evidence is captured when a browser test fails?") ranks the expected UI standards document **second**, tied on score with the defect triage document, because both mention evidence and screenshots. It still passes hit@3 but lowers hit@1. A future improvement is phrase or synonym matching (e.g. "browser" ↔ "UI").
- All four out-of-scope questions abstained, so the retriever did not return unrelated content.
- The retriever is keyword-based and deterministic, so results are repeatable. It does not understand meaning; paraphrased questions with no shared keywords may abstain.

## How to run
```bash
python -m rag.evaluate                  # writes reports/rag/rag-eval-results.json and .csv
python -m rag.cli "Which locators should Playwright UI tests use?"
```
The command exits with code 1 if a threshold is not met, so CI fails the build. CI runs it on every push and uploads the results as the `test-evidence` artifact.
