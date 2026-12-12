# MCP Integration Design

The project uses the Model Context Protocol (MCP) Python SDK with a FastMCP server over STDIO. MCP is the tool-integration boundary; it is not a separate autonomous agent.

## Tools
- `lookup_department`: maps a complaint category to a Mock CRM department.
- `check_department_sla`: retrieves the department's illustrative SLA.
- `create_service_ticket`: verifies an approval record with the backend before creating a Mock CRM ticket.
- `check_ticket_status`: reads the status of a ticket; it does not close or resolve tickets.

## Approval control
The backend records the human decision. Ticket creation is attempted only after approval verification succeeds. Rejected recommendations do not create tickets.

## Boundaries
The CRM is a local mock REST service backed by SQLite. No real municipal CRM or government system is connected. Configure separate internal and CRM API keys in local environment variables.
