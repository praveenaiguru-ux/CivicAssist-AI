# CivicAssist AI — Jury Q&A

**Is this a multi-agent system?**
No. It is a single analysis workflow with a classifier and supporting services. MCP exposes tools for CRM integration; it does not make the application a multi-agent system.

**What orchestration framework is used?**
The workflow is orchestrated in Python/FastAPI. The project does not use LangChain or LangGraph.

**What RAG approach is implemented?**
A custom semantic vector retrieval pipeline using ChromaDB. Policy text is chunked with overlap, embedded and searched by similarity. It is not hybrid BM25-plus-vector retrieval.

**What is MCP doing here?**
MCP provides a standard tool interface between the backend and CRM operations. The server exposes department lookup, SLA lookup, ticket creation and ticket-status lookup.

**How is ticket creation controlled?**
The backend persists a human approval decision. The MCP ticket-creation tool checks that approval server-side before it calls the Mock CRM API.

**Is Gemini mandatory?**
No. Gemini is optional. If it is not configured or unavailable, deterministic rules provide a fallback recommendation.

**Is the CRM real?**
No. It is a separate Mock CRM REST API backed by SQLite. No government or production CRM is connected.

**How is personal information protected?**
The prototype uses regex-based masking for common patterns such as email addresses and phone numbers. This is a basic demonstration control, not comprehensive anonymisation or regulatory compliance.

**How do you handle low confidence?**
A confidence estimate below the configured threshold adds a manual-review warning. The recommendation remains subject to human review.

**Can the system close tickets autonomously?**
No. The current tools support ticket creation after approval and ticket-status lookup only. They do not close or resolve tickets.
