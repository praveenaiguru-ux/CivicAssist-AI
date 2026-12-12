# Test Strategy and Test Cases

## Automated tests supplied
The repository includes starter pytest tests for selected security helpers. Run `pytest -q`. The current test suite is small and must not be interpreted as comprehensive coverage.

## Recommended additional tests
| Area | Example |
|---|---|
| Authentication | Valid login returns JWT; invalid password returns 401 |
| Authorisation | Unauthenticated and disallowed roles are rejected |
| PII masking | Email, phone, address and name examples; false positives |
| Guardrails | Short input rejected; suspicious input flagged |
| RAG | Seed policies and retrieve expected passage |
| Classifier | Gemini path, fallback path and invalid model output |
| Duplicate detection | Similar same-ward complaint flagged |
| Approval | Rejection creates no CRM ticket; verified approval creates one |
| MCP | Approval verification failure blocks ticket creation |
| CRM | API key required; unknown department rejected; repeat request handled |
| End-to-end | Submit, mask, analyse, review, approve and verify ticket/audit |

## Pilot evaluation
Measure classification accuracy, routing accuracy, priority agreement, retrieval relevance, false duplicate rate, human override rate, processing time and ticket-creation success. No benchmark results are claimed by this prototype.
