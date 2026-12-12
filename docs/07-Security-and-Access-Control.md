# Security and Access Control

## Prototype controls
- JWT bearer authentication.
- Role checks for application actions.
- Environment-based secrets rather than committed credentials.
- Basic input guardrails and regex-based PII masking.
- Separate API-key checks for Mock CRM and internal approval verification.
- Human approval gate before CRM ticket creation.
- Audit records for important actions.

## Important limitations
PII masking is regex-based and can miss sensitive data or over-mask ordinary text. Guardrails are limited phrase/input checks, not a comprehensive prompt-injection defence. Authentication and authorisation require independent review. No production compliance certification is claimed.

## Safe handling
Copy `.env.example` to `.env`, replace every placeholder with unique high-entropy values, and never commit `.env`, database files, logs or real citizen data. Use synthetic data only in this public repository.
