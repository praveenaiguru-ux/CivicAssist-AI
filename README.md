# CivicAssist AI

**AI-assisted citizen grievance classification, policy retrieval and service routing — with human approval before CRM ticket creation.**

CivicAssist AI is a hackathon MVP demonstrating how an AI co-pilot can help a municipal service team understand incoming complaints, retrieve relevant policy guidance, recommend a department and priority, draft a response, and route an approved case to a CRM.

> **Prototype disclosure:** This repository represents a hackathon prototype. It uses synthetic demonstration data and a Mock CRM, not a live government system. It is not production-ready and does not certify privacy, security, legal or regulatory compliance.

## What it demonstrates

- Streamlit caseworker interface and FastAPI backend.
- JWT login and role-based access checks.
- PII masking and basic complaint-input guardrails.
- Custom Python RAG pipeline using chunking, ChromaDB and semantic similarity retrieval.
- Google Gemini classification when configured, with deterministic rules-based fallback.
- Department, priority, urgency, SLA and response-draft recommendations.
- Potential duplicate-complaint detection using ChromaDB similarity search.
- Human review and approval/rejection workflow.
- MCP server over STDIO; ticket creation is routed to a separate Mock CRM REST API only after approval.
- SQLite persistence for application and Mock CRM demo data, including approvals and audit events.

## Architecture

```text
Streamlit UI
    |
FastAPI backend (JWT, RBAC, workflow)
    |
    +--> PII masking and input guardrails
    +--> Custom RAG: policy files -> chunks -> embeddings -> ChromaDB -> retrieved passages
    +--> Classifier / recommendation (configured LLM or rules-based fallback)
    +--> Duplicate similarity check
    |
Human review: approve / reject / edit
    |
Approved only
    |
MCP client (STDIO) -> MCP server tools -> Mock CRM REST API -> SQLite
```

## Technology stack

| Area | Technology |
|---|---|
| UI | Streamlit |
| API and orchestration | Python, FastAPI, Uvicorn |
| Authentication | JWT (PyJWT) |
| Vector store | ChromaDB persistent client |
| Embeddings | ChromaDB DefaultEmbeddingFunction |
| RAG | Custom Python chunking and semantic retrieval |
| LLM | Google GenAI SDK (optional) |
| Tool integration | MCP Python SDK, STDIO transport |
| Mock CRM | FastAPI REST API |
| Persistence | SQLite |
| Tests | pytest |

## Important implementation notes

- This is **custom RAG**, not Hybrid RAG. The current implementation uses semantic vector similarity retrieval and does not include a separate BM25/keyword retrieval stage.
- The project uses a single LLM analysis pipeline with rules-based fallback; MCP is the tool-integration layer, not a multi-agent framework.
- PII masking is a regex-based prototype control, not a guarantee of anonymisation or regulatory compliance.
- The similarity-derived relevance score is not an LLM confidence score.
- Ticket creation requires a server-side approval record; the prototype does not autonomously close tickets.
- ChromaDB's local index is generated at runtime and should not be committed.

## Local setup

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and set unique local secrets and demo-user passwords before the first backend startup. Add a Gemini API key only if you intend to use the Gemini-backed classifier. Never commit `.env`.

3. Start the Mock CRM:

   ```bash
   uvicorn mock_crm.main:app --host 127.0.0.1 --port 8001
   ```

4. Start the backend in another terminal:

   ```bash
   uvicorn backend.main:app --host 127.0.0.1 --port 8000
   ```

5. Start Streamlit in a third terminal:

   ```bash
   streamlit run app.py --server.port 8501
   ```

Open the UI at `http://localhost:8501`. Backend Swagger is available at `http://localhost:8000/docs`; Mock CRM Swagger is at `http://localhost:8001/docs`.

The MCP server is launched by the backend as an STDIO subprocess and does not need a separate network port.

## Configuration and secrets

The `.env.example` file contains non-working placeholders only. Configure unique values locally for `JWT_SECRET`, `INTERNAL_API_KEY`, `CRM_API_KEY`, and the demo-user password variables. Keep actual credentials in a local `.env` file, which is excluded by `.gitignore`.

## Testing

The current project includes a small security-focused pytest starter suite. It is not comprehensive test coverage. Run:

```bash
PYTHONPATH=. python -m pytest -q
```

## Repository structure

```text
app.py
frontend/        Streamlit dashboard
backend/         FastAPI app, database and schemas
ai_engine/       classifier, chunking, embeddings, RAG and duplicate checks
mcp_server/      MCP tools and STDIO server
mock_crm/        Mock CRM REST service and SQLite access
security/        PII masking, guardrails and permissions
knowledge_base/  synthetic policy, SLA and escalation references
data/            synthetic demo complaints
tests/           starter automated tests
docs/            product and technical documentation
demo/            jury presentation materials
```

## Limitations and future scope

This MVP is intended for demonstration and learning. Production use would require a threat model, formal privacy review, stronger secrets management, robust identity integration, policy governance and versioning, comprehensive tests, observability, resilience controls, accessibility review, and integration with an authorised production case-management system.


## Architecture and demo references

- [System architecture diagram (SVG)](docs/diagrams/CivicAssist_AI_System_Architecture.svg)
- [Architecture source (Mermaid)](docs/diagrams/CivicAssist_AI_Architecture.mmd)
- [Demo presentation narrative](demo/README.md)
- [Jury Q&A](demo/Jury-QA.md)
- [Runbook and demo flow](docs/13-Runbook-and-Demo-Flow.md)

The original editable PowerPoint deck and PDF jury guide are retained in the project source archive; this repository currently includes their text-accessible narrative and Q&A equivalents rather than the binary office/PDF files.
