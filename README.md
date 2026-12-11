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

# Start the synthetic demo service in terminal 1
python mock_app/server.py

# Run checks in terminal 2
pytest tests/unit tests/api -q
pytest tests/ui -q
python scripts/run_quality_checks.py
```

The demo service uses synthetic records and is not connected to any real system.

## Repository map

```text
.claude/                 Claude project instructions, agents and skills
.github/workflows/       CI workflow
config/                  Environment-independent test configuration
docs/                    Architecture, strategy, runbooks and integration notes
mock_app/                Synthetic local application/API for safe demonstrations
rag/                     Small deterministic retrieval/evaluation starter
scripts/                 Quality gates, evidence and secret scanning
src/                     Reusable framework code and adapters
tests/
  api/                   API contract and behavior tests
  data/                  Data validation/reconciliation examples
  integration/           Cross-component tests
  ui/                    Playwright browser tests
  unit/                  Framework unit tests
reports/                 Generated test evidence (kept empty in Git)
```

## Mabl integration

`src/integrations/mabl/` contains an adapter boundary and configuration example. Add your approved Mabl API integration only after confirming the API endpoints, workspace permissions and authentication method available to your organization. Do not store API keys in source control. Use environment variables or your CI secret store.

## Common commands

```bash
pytest tests/unit -q
pytest tests/api -q
pytest tests/ui -q --tracing=retain-on-failure --screenshot=only-on-failure
pytest tests -q --junitxml=reports/junit.xml
python scripts/check_secrets.py
python scripts/check_evidence.py reports/junit.xml
python -m rag.cli "What data is safe to use in this demo?"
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
