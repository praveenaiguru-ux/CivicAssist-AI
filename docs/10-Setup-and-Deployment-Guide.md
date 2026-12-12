# Setup and Deployment Guide

1. Install a supported Python version and create/activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and replace all placeholder secrets with unique random values. Configure optional Gemini credentials only if using the LLM path.
4. Start Mock CRM: `uvicorn mock_crm.main:app --host 127.0.0.1 --port 8001`.
5. Start backend: `uvicorn backend.main:app --host 127.0.0.1 --port 8000`.
6. Start Streamlit: `streamlit run app.py --server.port 8501`.

The backend launches the MCP server as a managed STDIO subprocess. The first ChromaDB initialization may download its default embedding model.

## Two-machine demo
Run Mock CRM on a second trusted laptop and set `CRM_API_URL` on the backend machine to that laptop's private-LAN address and port 8001. Configure matching CRM API keys on both machines and restrict network access to the trusted LAN.

## Deployment status
No cloud deployment, container image, CI/CD pipeline or production infrastructure is included. Production use requires security, privacy, resilience, monitoring, backup, network and operational reviews.
