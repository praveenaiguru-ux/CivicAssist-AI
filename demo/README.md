# CivicAssist AI — Demo Materials

The original hackathon presentation deck and seven-page jury guide are retained as project artefacts outside this repository. This folder contains a text-accessible presentation narrative and a concise demo script.

## Four-minute presentation narrative

### 1. Problem and context — 30 seconds
Citizen grievances arrive through multiple channels and are often unstructured. Manual classification and routing can delay the response and make service levels harder to track.

### 2. Proposed solution — 45 seconds
CivicAssist AI assists the caseworker by masking common personal identifiers, understanding the complaint, retrieving relevant policy/SLA passages, recommending a department and priority, and drafting a response.

### 3. Architecture and AI workflow — 60 seconds
The Streamlit UI calls a FastAPI backend. A custom Python RAG pipeline retrieves policy chunks from ChromaDB. Gemini can be used for classification when configured; a deterministic rules-based fallback is available. Similarity search flags possible duplicate complaints.

### 4. Human approval and MCP integration — 60 seconds
The recommendation is not actioned automatically. A human can edit, approve or reject it. On approval, the backend verifies the approval record and invokes MCP tools over STDIO to create a ticket in the separate Mock CRM API.

### 5. Impact, limitations and next steps — 45 seconds
The MVP demonstrates a controlled workflow from complaint intake to a traceable mock ticket. It uses synthetic data and a Mock CRM. Future work includes stronger security, policy governance, labelled evaluation, broader testing and approved production CRM integration.

## One-minute Q&A handoff
Emphasise that this is a proof of concept, not a production government deployment. Explain the human-in-the-loop control, the semantic RAG design, MCP as a tool-integration protocol, and the use of synthetic policies and a Mock CRM.
