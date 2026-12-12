# Architecture Decision Records

## ADR-001: Streamlit for the hackathon UI
**Decision:** Use Streamlit for a rapid caseworker-facing demo.
**Rationale:** Enables a compact UI with Python and minimal frontend build overhead.
**Trade-off:** Less control over complex UX and production frontend requirements.

## ADR-002: FastAPI for backend orchestration
**Decision:** Use FastAPI to expose authenticated complaint, analysis and approval endpoints.
**Rationale:** Python integration with AI and MCP libraries, typed request schemas and OpenAPI docs.

## ADR-003: ChromaDB for semantic retrieval
**Decision:** Store policy chunks and complaint vectors in ChromaDB.
**Rationale:** Local persistent vector retrieval suitable for a short prototype.
**Trade-off:** No hybrid BM25 retrieval, reranking or formal retrieval evaluation.

## ADR-004: MCP for CRM tool boundary
**Decision:** Use MCP tools over STDIO to isolate CRM operations from analysis.
**Rationale:** Demonstrates a structured tool interface with explicit approval verification.
**Trade-off:** The connector is a local Mock CRM and requires production integration work.

## ADR-005: Human approval before ticket creation
**Decision:** Require an approval record before MCP ticket creation.
**Rationale:** Keep a human accountable for final routing and prevent autonomous ticket creation from an unreviewed model suggestion.
