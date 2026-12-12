# Limitations and Roadmap

## Current prototype limitations
- Local hackathon MVP with Mock CRM and synthetic data.
- Synthetic policy/SLA values are not official government guidance.
- Custom semantic RAG only; no BM25/keyword fusion or reranking.
- ChromaDB default embedding function; no formal embedding evaluation.
- Basic regex PII masking and limited prompt-injection phrase checks.
- Optional Gemini integration with deterministic fallback.
- Confidence estimate is not calibrated.
- Similarity duplicate flags can produce false positives/negatives.
- Small starter test suite; no comprehensive integration/load testing.

## Suggested roadmap
1. Stabilise the MVP with integration tests, error handling and structured logs.
2. Strengthen security: least privilege, secret management, TLS, rate limits and independent security testing.
3. Add policy ownership, versioning, freshness checks and ingestion governance.
4. Evaluate retrieval and classification with a labelled test set; calibrate confidence and monitor human overrides.
5. Consider hybrid retrieval only if evaluation shows a measurable need.
6. Integrate approved real CRM systems with formal API contracts and audit controls.
7. Prepare operational controls: monitoring, backup, resilience, accessibility, multilingual support and load testing.
