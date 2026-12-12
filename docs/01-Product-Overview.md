# CivicAssist AI — Product Overview

CivicAssist AI is a hackathon MVP that assists municipal service teams with citizen grievance triage. It accepts an unstructured complaint, masks common PII patterns, retrieves relevant synthetic policy/SLA passages, recommends a category, department, priority and response, and routes the recommendation through a human approval step.

## Users
- Agent/caseworker: records and reviews complaints.
- Supervisor: approves or rejects recommendations.
- Administrator: manages access and prototype configuration.

## MVP capabilities
Complaint intake, basic validation, regex-based PII masking, classification, semantic policy retrieval, similarity-based duplicate flagging, human approval/rejection, MCP-mediated Mock CRM ticket creation and audit records.

## Explicit exclusions
No live government integration, citizen identity verification, payment processing, emergency dispatch, autonomous case closure, or production-grade privacy/compliance assurance.

## Evaluation measures for a future pilot
Classification and routing accuracy, first-response time, human override rate, duplicate-flag precision/recall and ticket-creation success rate. These are proposed measures, not achieved results.
