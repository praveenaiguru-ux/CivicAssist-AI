# Database Design

## Application SQLite
| Table | Purpose |
|---|---|
| `users` | User ID, username, password hash and role |
| `complaints` | Complaint ID, masked text, ward, source channel, category, status and timestamp |
| `analyses` | Stored AI analysis JSON keyed by complaint ID |
| `approvals` | Approval ID, complaint, actor, decision, approved values and CRM ticket ID |
| `audit_logs` | Actor, action, target, outcome and timestamp |

## Mock CRM SQLite
| Table | Purpose |
|---|---|
| `departments` | Demonstration department catalogue |
| `sla_rules` | Synthetic SLA hours by department |
| `tickets` | CRM ticket, source complaint, assignment, priority, response, status and timestamp |

## ChromaDB
- `civic_policies`: policy chunks and document/section metadata.
- `citizen_complaints`: masked complaint text and ward metadata for similarity matching.

Database files and vector indexes are runtime-generated and should not be committed.
