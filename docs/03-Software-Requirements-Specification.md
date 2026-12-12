# Software Requirements Specification (SRS)

## System context
A Streamlit frontend communicates with a FastAPI backend. The backend coordinates authentication, complaint persistence, PII masking, guardrails, semantic retrieval, classification, duplicate checks and approval workflow. An MCP server exposes tools that interact with a separate Mock CRM REST API.

## Functional requirements
1. Authenticate users and issue JWT bearer tokens.
2. Accept complaint text, ward and source channel.
3. Validate complaint input and apply basic PII masking.
4. Retrieve relevant passages from ChromaDB.
5. Produce category, urgency, priority, rationale and draft response.
6. Flag potentially similar complaints in the same ward.
7. Persist human approval or rejection.
8. On approval, invoke the MCP ticket-creation tool and persist the returned CRM ticket ID.
9. Expose complaint and dashboard views.

## Non-functional considerations
Security, privacy, reliability, maintainability and performance require further validation. The current implementation is a local hackathon prototype with synthetic data and basic controls.

## Interfaces
Browser → Streamlit (8501) → FastAPI (8000) → MCP over STDIO → Mock CRM REST API (8001). SQLite and ChromaDB provide local persistence.
