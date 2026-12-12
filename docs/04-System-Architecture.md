# System Architecture

## Logical flow
```mermaid
flowchart TD
  A[Citizen complaint] --> B[Streamlit intake]
  B --> C[FastAPI backend]
  C --> D[Input guardrails and PII masking]
  D --> E[Complaint persistence]
  E --> F[ChromaDB semantic policy retrieval]
  F --> G[Classifier: Gemini optional, rules fallback]
  G --> H[Duplicate similarity check]
  H --> I[Recommendation and evidence]
  I --> J{Human approval}
  J -->|Reject| K[Audit rejection]
  J -->|Approve| L[MCP client]
  L --> M[MCP server over STDIO]
  M --> N[Approval verification]
  N --> O[Mock CRM REST API]
  O --> P[Ticket ID and audit trail]
```

## Runtime components
- Streamlit UI: default port 8501.
- FastAPI backend: default port 8000.
- Mock CRM API: default port 8001.
- MCP server: launched by the backend as an STDIO subprocess.
- SQLite: application and Mock CRM records.
- ChromaDB: policy chunks and complaint similarity vectors.

## Deployment topology
The demo can run on one machine. The original demonstration also supports running the Mock CRM on a second trusted laptop; configure the CRM URL and shared API key accordingly. Do not expose development services directly to the public internet.
