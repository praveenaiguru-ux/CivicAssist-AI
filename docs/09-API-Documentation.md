# API Overview

Interactive OpenAPI documentation is available at `http://localhost:8000/docs` for the backend and `http://localhost:8001/docs` for Mock CRM when running locally.

## Backend
| Method | Path | Purpose |
|---|---|---|
| GET | `/api/health` | Backend health |
| POST | `/api/auth/login` | Authenticate and return JWT |
| POST | `/api/complaints` | Submit complaint |
| GET | `/api/complaints` | List complaints |
| GET | `/api/complaints/{cid}` | Complaint details and analysis |
| POST | `/api/complaints/{cid}/analyze` | Run retrieval, classification and duplicate check |
| POST | `/api/approvals` | Approve/reject recommendation |
| GET | `/api/dashboard/metrics` | Dashboard metrics |
| GET | `/internal/approvals/{aid}` | Internal approval verification |

## Mock CRM
| Method | Path | Purpose |
|---|---|---|
| GET | `/api/health` | Health check |
| GET | `/api/departments` | List departments |
| GET | `/api/sla/{department_id}` | Retrieve illustrative SLA |
| POST | `/api/tickets` | Create ticket |
| GET | `/api/tickets` | List tickets |
| GET | `/api/tickets/{ticket_id}` | Ticket details/status |

Most application routes require a bearer token. Mock CRM routes require the configured CRM API key. These are prototype interfaces; validate contracts and authorisation before external use.
