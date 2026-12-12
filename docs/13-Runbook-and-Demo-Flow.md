# Runbook and Demo Flow

## Start-up order
1. Start Mock CRM on port 8001.
2. Start FastAPI backend on port 8000. Startup initialises SQLite and seeds ChromaDB policy chunks.
3. Start Streamlit on port 8501.
4. Confirm both health endpoints return an OK status.
5. Sign in using the demo usernames and the passwords configured in the local `.env`.

## Four-minute demonstration
1. **Problem and intake:** explain that citizen complaints arrive in free text and can be difficult to route consistently.
2. **Submit:** enter a synthetic complaint such as a prolonged garbage-collection issue in a ward.
3. **AI assistance:** show masked complaint text, category, urgency, priority, SLA recommendation and retrieved policy passages.
4. **Human control:** edit the suggested response or department and approve/reject the recommendation.
5. **MCP and CRM:** approve the case and show the Mock CRM ticket ID; explain that approval verification is checked server-side.
6. **Close:** state the prototype limitations and future scope.

## Failure handling
- If login fails, confirm the configured demo passwords and whether the database was initialised after setting them.
- If no policy passages appear, confirm the knowledge_base files exist and inspect ChromaDB startup output.
- If CRM creation fails, verify CRM_API_URL, CRM_API_KEY and INTERNAL_API_KEY match the local configuration.
- Use synthetic complaint data only. Never demonstrate with real citizen personal information.
