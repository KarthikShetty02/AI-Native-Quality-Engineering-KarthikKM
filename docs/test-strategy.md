# Test Strategy

## Layers
- Unit: pure functions, validators and adapter behavior.
- API: request/response contracts, validation, authorization and error handling.
- UI: critical user journeys and accessibility-oriented selectors.
- Data: schema, completeness, uniqueness and reconciliation checks.
- Integration: only approved test systems; no live customer transactions.

## Coverage dimensions
Positive, negative, boundary, role/permission, auditability, idempotency, concurrency, resilience and accessibility.

## Traceability
Use requirement IDs (`REQ-*`) and test IDs (`TC-*`) in names or metadata. Keep a reviewed test matrix in this folder.

## Exit criteria
All critical tests pass; failures are triaged; no secrets are detected; evidence is retained; unresolved risks are accepted by an authorized human.
