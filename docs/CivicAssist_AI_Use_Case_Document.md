# CivicAssist AI — Use Case Document

**Project:** CivicAssist AI — Public Services Citizen Request Intelligent Routing and Response System  
**Document type:** Hackathon MVP use-case specification  
**Implementation timebox:** 4 hours  
**Status:** Prototype / demonstration scope

---

## 1. Executive summary

CivicAssist AI is an AI-assisted workflow that helps a municipal service team review incoming citizen complaints. It classifies the request, recommends the responsible department and priority, retrieves relevant policy and service-level guidance, drafts a response, and prepares a service ticket.

A human supervisor remains in control. The system must receive an explicit approval before it creates a ticket in the Mock CRM through MCP tools.

The hackathon implementation uses synthetic complaints, synthetic policy and SLA references, and a Mock CRM. It is a demonstration prototype, not a live government service.

## 2. Use cases considered

Three candidate use cases were considered for the four-hour hackathon:

| # | Candidate use case | Main capability |
|---|---|---|
| 1 | Legacy Code Assistant | Understand legacy code and assist with explanation, analysis or modernization |
| 2 | Healthcare Clinical Note Summarization and Decision Support Agent | Summarize clinical notes and support clinical decision workflows |
| 3 | Public Services Citizen Request Intelligent Routing and Response System | Classify citizen complaints, retrieve policy guidance and route approved requests |

### 2.1 Why Use Case 3 was selected

The Public Services Citizen Request Intelligent Routing and Response System was selected as the most achievable option within the four-hour timebox.

- **Manageable input:** Complaints can be represented as short text records and synthetic sample data.
- **Clear RAG fit:** Department policies, escalation rules and service-level references can be stored as documents and retrieved using vector similarity.
- **Bounded MCP integration:** A small set of tools can look up departments and SLAs, check ticket status, and create a ticket after approval.
- **Visible human-in-the-loop control:** A supervisor approval step makes the workflow easy to explain and demonstrate.
- **Lower domain burden:** It avoids the clinical safety and specialist validation requirements associated with healthcare decision support.
- **Demonstrable end-to-end flow:** A complaint can be entered, analysed, reviewed and sent to a simulated CRM within the hackathon window.

The selection was based on prototype feasibility and demo clarity, not on a claim that public-sector deployment is simple or low-risk.

## 3. Problem statement

Municipal service teams may receive citizen complaints about waste collection, water supply, road maintenance, electricity and public safety through multiple channels. Manually reviewing and routing each complaint can lead to inconsistent categorisation, delays, incorrect department assignment and limited visibility into service-level expectations.

CivicAssist AI demonstrates how an AI-assisted caseworker workflow can help staff:

- Understand and categorise a complaint.
- Identify the likely responsible department.
- Determine urgency and recommended priority.
- Retrieve relevant policy and SLA information.
- Prepare a clear response draft.
- Route the request to a simulated CRM after human approval.

## 4. Objectives

1. Reduce the manual effort involved in initial complaint triage.
2. Improve consistency of department and priority recommendations.
3. Ground recommendations in retrieved policy and SLA references.
4. Keep a human supervisor responsible for the final routing decision.
5. Demonstrate controlled system-to-system ticket creation using MCP.
6. Maintain a basic record of decisions and actions for demonstration and audit visibility.

## 5. Actors and systems

| Actor / system | Responsibility |
|---|---|
| Citizen | Submits a service complaint; represented by synthetic demo input in the MVP |
| Caseworker / Agent | Enters or reviews the complaint and initiates analysis |
| CivicAssist AI | Masks detected PII, checks input, classifies the complaint, retrieves guidance and prepares recommendations |
| RAG knowledge base | Stores synthetic policy, escalation and SLA reference documents |
| MCP client and MCP server | Expose controlled tools for department/SLA lookup and approved CRM actions |
| Supervisor | Reviews, edits, approves or rejects the recommendation |
| Mock CRM | Receives approved ticket creation requests and returns a simulated ticket ID |
| Administrator | Manages demonstration users and configuration, where enabled |

## 6. Primary use case: Analyse and route a citizen complaint

**Use case ID:** UC-01  
**Primary actor:** Caseworker / Agent  
**Supporting actor:** Supervisor  
**Goal:** Produce a grounded routing recommendation and create a Mock CRM ticket only after approval.

### Preconditions

- The application and its supporting services are running.
- The caseworker is authenticated with an authorised role.
- The synthetic policy and SLA documents are available to the RAG pipeline.
- The Mock CRM service is reachable for ticket creation.
- The user has a complaint to submit or review.

### Trigger

The caseworker enters a citizen complaint and selects the action to analyse or process it.

### Main success flow

1. **Complaint capture:** The caseworker enters the complaint text and any available demonstration metadata, such as ward or location.
2. **Input checks:** The backend validates the input and applies basic guardrails.
3. **PII masking:** The prototype applies regex-based masking to patterns such as email addresses, phone numbers and selected personal details before downstream analysis.
4. **Classification:** The AI analysis pipeline identifies the likely complaint category, department, urgency and recommended priority.
5. **Policy retrieval:** The RAG component chunks and searches the synthetic policy and SLA knowledge base using semantic similarity.
6. **Recommendation preparation:** The system combines the complaint analysis and retrieved context to prepare a recommended department, priority, SLA guidance and response draft.
7. **Duplicate check:** The system checks for potentially similar complaints and flags possible duplicates for human consideration.
8. **Human review:** The supervisor reviews the complaint, supporting context and recommendation. The supervisor may edit, approve or reject it.
9. **Approval verification:** When approved, the backend verifies the approval record and authorisation on the server side.
10. **MCP tool invocation:** The MCP client invokes the relevant MCP server tool to create the ticket in the separate Mock CRM service.
11. **CRM response:** The Mock CRM stores the ticket and returns a ticket identifier.
12. **Audit and display:** The application records the decision/action and displays the resulting ticket reference and status to the user.

### Alternative and exception flows

| Condition | Expected behaviour |
|---|---|
| Complaint text is empty or too short | Ask the caseworker to provide more detail; do not proceed with analysis |
| Input guardrail flags suspicious content | Return a validation message and request a rephrased complaint |
| PII patterns are detected | Mask supported patterns; masking is best-effort and not guaranteed anonymisation |
| No sufficiently relevant policy context is retrieved | Flag the recommendation for manual review; do not imply that a policy answer is verified |
| Analysis confidence/relevance is low | Display a low-confidence/manual-review indication |
| Similar complaint is found | Flag it as a possible duplicate; leave the decision to the human reviewer |
| Supervisor rejects the recommendation | Do not create a CRM ticket; retain the decision where audit logging is enabled |
| Supervisor edits the recommendation | Use the reviewed values for the approved routing action |
| Approval record is missing or invalid | Reject the ticket-creation request |
| Mock CRM is unavailable or returns an error | Display the failure; do not report a successful ticket creation |
| MCP tool call fails | Display an integration error and retain the case for manual follow-up |

### Postconditions

**On approval and successful CRM response:**
- A ticket exists in the Mock CRM.
- The returned ticket ID is displayed.
- The approval and action are recorded where audit logging is enabled.

**On rejection or failed approval:**
- No ticket is created through the approved workflow.
- The case remains available for review or correction.

## 7. Supporting use cases

### UC-02 — Retrieve department and SLA guidance

**Primary actor:** CivicAssist AI  
**Goal:** Obtain relevant department and service-level reference information.

1. The analysis identifies a likely service category.
2. The system requests department or SLA information using the available MCP lookup tools and/or retrieved knowledge-base content.
3. The tool returns the matching reference data.
4. The system presents the information as supporting context for the caseworker and supervisor.

### UC-03 — Review and decide on a recommendation

**Primary actor:** Supervisor  
**Goal:** Retain human control over complaint routing.

1. The supervisor opens a case awaiting review.
2. The supervisor checks the complaint, recommendation, retrieved policy context and possible duplicate warning.
3. The supervisor may edit the proposed department, priority or response.
4. The supervisor approves or rejects the recommendation.
5. The backend records the decision and makes the approval state available to the ticket-creation control.

### UC-04 — Check ticket status

**Primary actor:** Caseworker / Agent  
**Goal:** Retrieve the status of an existing Mock CRM ticket.

1. The caseworker provides a ticket reference.
2. The application invokes the MCP ticket-status lookup tool.
3. The MCP server obtains the status from the Mock CRM API.
4. The application displays the returned ticket information.

## 8. Functional requirements

| ID | Requirement | MVP expectation |
|---|---|---|
| FR-01 | Complaint capture | Accept complaint text through the application UI |
| FR-02 | Input validation | Reject empty or insufficient input and apply basic guardrails |
| FR-03 | PII masking | Apply regex-based masking to supported patterns |
| FR-04 | Complaint classification | Recommend category, department, urgency and priority |
| FR-05 | Policy retrieval | Retrieve relevant synthetic policy/SLA passages from ChromaDB |
| FR-06 | Response drafting | Generate a suggested response for human review |
| FR-07 | Duplicate detection | Identify and flag potentially similar complaints |
| FR-08 | Human approval | Allow authorised supervisor approval or rejection |
| FR-09 | Approval enforcement | Require server-side approval verification before ticket creation |
| FR-10 | MCP integration | Use MCP tools for controlled lookups and CRM actions |
| FR-11 | Mock CRM ticket creation | Create a simulated ticket only after approval |
| FR-12 | Ticket status lookup | Retrieve the status of a Mock CRM ticket |
| FR-13 | Audit visibility | Record key workflow decisions and actions where enabled |

## 9. Non-functional and control expectations

These are prototype expectations, not production certifications.

- **Security:** Use authenticated access, role checks and server-side approval verification.
- **Privacy:** Apply basic PII masking before analysis; do not treat regex masking as complete anonymisation.
- **Human oversight:** Do not create a ticket without an explicit, valid approval record.
- **Traceability:** Make the recommendation, review decision and resulting ticket reference visible.
- **Resilience:** Handle unavailable services and tool failures without displaying false success.
- **Explainability:** Show retrieved policy/SLA context alongside the recommendation where available.
- **Maintainability:** Keep UI, API, AI/RAG, MCP and Mock CRM responsibilities separated.

## 10. Hackathon MVP scope

### Included

- Streamlit caseworker dashboard.
- FastAPI backend.
- JWT-based authentication and role checks.
- Basic regex-based PII masking and input guardrails.
- Complaint classification using the configured Gemini integration, with deterministic rules-based fallback.
- Custom Python RAG pipeline using chunking and ChromaDB semantic similarity retrieval.
- Synthetic policy, escalation and SLA documents.
- Potential duplicate detection using vector similarity.
- Supervisor review, edit, approve and reject workflow.
- MCP server over STDIO with controlled lookup and ticket actions.
- Separate Mock CRM REST API backed by SQLite.
- Basic audit records and demonstration data.

### Explicitly excluded from the four-hour MVP

- Live citizen portals, email, social-media or messaging-channel ingestion.
- Integration with a real government CRM or production case-management system.
- Autonomous ticket creation without human approval.
- Autonomous ticket closure or resolution.
- Emergency dispatch or autonomous public-safety decisions.
- Production-grade identity, privacy, security or regulatory compliance.
- Custom model training or fine-tuning.
- A multi-agent orchestration architecture.
- Hybrid retrieval combining BM25/keyword search with vector search.
- Production-scale monitoring, availability and disaster recovery.

## 11. Acceptance criteria for the demonstration

The MVP demonstration is considered successful when:

1. A caseworker can submit a synthetic citizen complaint through the UI.
2. The application validates the complaint and masks supported PII patterns.
3. The system produces a plausible category, department, urgency and priority recommendation.
4. Relevant synthetic policy/SLA context is retrieved and shown to the reviewer.
5. A possible duplicate can be flagged for human review.
6. A supervisor can edit and approve or reject a recommendation.
7. A rejected or unapproved case cannot create a Mock CRM ticket through the workflow.
8. An approved case can invoke the MCP ticket-creation tool and receive a Mock CRM ticket ID.
9. The ticket ID or integration error is displayed accurately.
10. The caseworker can use the ticket-status lookup flow for an existing demo ticket.

## 12. High-level architecture and workflow

```text
Caseworker / Agent
       |
       v
Streamlit Complaint Dashboard
       |
       v
FastAPI Backend
       |
       +--> Input validation and guardrails
       +--> Regex-based PII masking
       +--> Classification / recommendation
       +--> Custom RAG --> ChromaDB policy and SLA knowledge base
       +--> Duplicate similarity check
       |
       v
Supervisor Review
   |           |
 Reject      Approve
   |           |
 No ticket     v
          Server-side approval verification
                   |
                   v
              MCP Client (STDIO)
                   |
                   v
               MCP Server
                   |
                   v
             Mock CRM REST API
                   |
                   v
              SQLite Ticket Store
                   |
                   v
           Ticket ID / Status / Audit
```

## 13. Demonstration scenarios

| Scenario | Sample complaint | Expected demonstration |
|---|---|---|
| Sanitation | “Garbage has not been collected for four days and there is a bad smell.” | Sanitation recommendation, policy/SLA context, supervisor approval and mock ticket |
| Water supply | “There is a water pipe leak near the public park.” | Water Supply recommendation and relevant SLA guidance |
| Road maintenance | “There is a large pothole on the main road.” | Road Maintenance recommendation and priority guidance |
| Public safety | “An electrical wire is sparking near the school gate.” | Critical flag and immediate human review; no autonomous emergency dispatch |
| Duplicate | Submit a complaint similar to an existing demo complaint | Possible duplicate warning for reviewer assessment |
| Approval rejection | Reject a proposed complaint route | No CRM ticket is created |
| CRM failure | Make the Mock CRM unavailable during an approved attempt | Clear failure message; no false ticket-success confirmation |

All sample scenarios and policy references are synthetic demonstration content.

## 14. Known limitations and future enhancements

The prototype demonstrates a workflow, not a deployable municipal platform. Before any real-world use, it would need:

- Formal privacy, security, threat-model and legal reviews.
- Stronger PII detection and validation, including multilingual and unstructured inputs.
- Governed, authoritative policy content with ownership, versioning and review dates.
- Calibrated evaluation of classification, retrieval quality and routing accuracy.
- Comprehensive automated and integration tests.
- Robust identity, access management, secrets management and audit controls.
- Operational monitoring, retries, idempotency and service resilience.
- Accessibility, language and usability testing with representative users.
- Integration with an authorised production case-management system and approved operating procedures.

## 15. Summary

CivicAssist AI was selected from three hackathon ideas because its text-based input, document-grounded RAG workflow, limited MCP tool set and explicit human approval step made it the most achievable end-to-end demonstration within four hours.

The resulting MVP demonstrates an AI-assisted public-service complaint workflow while keeping ticket creation under human control and using synthetic data and a Mock CRM throughout.
