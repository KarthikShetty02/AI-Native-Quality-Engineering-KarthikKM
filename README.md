# AI-Native Quality Engineering Workbench

A starter repository for AI-assisted quality engineering across UI, API, service, data and knowledge-grounded testing. It is inspired by the architecture of the public [Claude AI-Native Testing](https://github.com/lohitchalageri/Claude-AI-Native-Testing) repository, but the implementation and examples here are original.

## Design principles
- Deterministic tests remain the source of truth; AI proposes and explains, not silently approves.
- Use synthetic data only. Never commit credentials, customer/beneficiary data, production URLs or tokens.
- Keep UI, API, data, AI/RAG and integration tests independently runnable.
- Preserve evidence: JUnit XML, traces, screenshots and machine-readable evaluation results.
- Require human review for generated tests and release decisions.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium

# Run everything (the mock app starts automatically during tests)
pytest tests -v
python -m rag.evaluate
python scripts/run_quality_checks.py

# Optional: open the demo app yourself at http://127.0.0.1:8000
python mock_app/server.py
```

The demo app (a Member Lookup page plus a JSON API) uses synthetic records only and is not connected to any real system.

## What is tested
| Layer | Location | What it covers |
|---|---|---|
| Unit | `tests/unit` | Data-quality helpers, RAG retriever and RAG evaluation logic |
| Data | `tests/data` | Synthetic fixture completeness and uniqueness |
| Integration | `tests/integration` | Mabl adapter contract (credentials required) |
| API | `tests/api` | Health check, member contract, safe 404 error |
| UI | `tests/ui` | 7 Playwright tests for the Member Lookup page (see `docs/ui-test-report.md`) |
| RAG | `rag/evaluate.py` | Retrieval quality on 19 questions with release-gate thresholds (see `docs/rag-evaluation.md`) |

Latest RAG evaluation results are committed in `reports/rag/`.

## Repository map

```text
.claude/                 Claude project instructions, agents and skills
.github/workflows/       CI workflow
config/                  Environment-independent test configuration
docs/                    Architecture, strategy, runbooks and integration notes
mock_app/                Synthetic local application/API for safe demonstrations
rag/                     Keyword retriever, knowledge base, evaluation dataset and scorer
scripts/                 Quality gates, evidence and secret scanning
src/                     Reusable framework code and adapters
tests/
  api/                   API contract and behavior tests
  data/                  Data validation/reconciliation examples
  integration/           Cross-component tests
  ui/                    Playwright browser tests
  unit/                  Framework unit tests
reports/                 Generated test evidence (only reports/rag is committed)
```

## Mabl integration

`src/integrations/mabl/` contains an adapter boundary and configuration example. Add your approved Mabl API integration only after confirming the API endpoints, workspace permissions and authentication method available to your organization. Do not store API keys in source control. Use environment variables or your CI secret store.

## Common commands

```bash
pytest tests/unit -q
pytest tests/api -q
pytest tests/ui -q --tracing=retain-on-failure --screenshot=only-on-failure --output=reports/playwright
pytest tests -q --junitxml=reports/junit.xml
python scripts/check_secrets.py
python scripts/check_evidence.py reports/junit.xml
python -m rag.evaluate
python -m rag.cli "Which locators should Playwright UI tests use?"
```

## Environment variables

Copy `.env.example` to `.env` for local work. `.env` is ignored by Git.

| Variable | Purpose |
|---|---|
| `BASE_URL` | Local demo base URL |
| `MABL_API_KEY` | Optional Mabl credential; never commit |
| `MABL_WORKSPACE_ID` | Optional Mabl workspace identifier |
| `ANTHROPIC_API_KEY` | Optional future LLM/RAG integration; never commit |

## Extending for a real project
1. Replace the synthetic API with a test environment endpoint.
2. Add approved, masked test fixtures and contract schemas.
3. Implement the Mabl adapter against your organization's documented API.
4. Add project-specific workflows and access-control tests.
5. Review AI-generated test cases manually and map them to requirements.
6. Gate merges on deterministic tests, secret scanning and evidence checks.

See `docs/architecture.md`, `docs/mabl-integration.md` and `docs/runbook.md`.
