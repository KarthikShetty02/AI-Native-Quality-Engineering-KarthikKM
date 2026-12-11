# Architecture

```text
Requirements + human-reviewed acceptance criteria
                  |
       AI planning / review agents
                  |
      Risk-based test specifications
                  |
   +--------------+--------------+
   |              |              |
  UI             API          Data checks
Playwright      requests      validators
   |              |              |
   +--------------+--------------+
                  |
       Test evidence + quality gates
                  |
          Human release decision

Optional knowledge path: approved docs -> chunking/retrieval -> cited answer
Optional Mabl path: approved Mabl workspace -> adapter -> run metadata/evidence
```

AI assists with test design, generation and triage. Deterministic tests and human approval remain authoritative.
