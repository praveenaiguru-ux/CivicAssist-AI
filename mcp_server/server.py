import os,requests
from mcp.server.fastmcp import FastMCP
mcp=FastMCP("CivicAssist-CRM")
CRM=os.getenv("CRM_API_URL","http://localhost:8001")
BACKEND=os.getenv("BACKEND_URL","http://127.0.0.1:8000")
KEY=os.getenv("INTERNAL_API_KEY","")
CRM_KEY=os.getenv("CRM_API_KEY","")
HEADERS={"X-CRM-API-Key":CRM_KEY}
@mcp.tool()
def lookup_department(category:str)->dict:
    """Look up the department matching a complaint category."""
    rows=requests.get(f"{CRM}/api/departments",headers=HEADERS,timeout=10).json()
    mapping={"sanitation":"DEPT-001","water supply":"DEPT-002","electricity":"DEPT-003","road maintenance":"DEPT-004","public safety":"DEPT-005"}
    wanted=mapping.get(category.lower())
    for row in rows:
        if row["department_id"]==wanted:return row
    return {"error":"Department not found"}
@mcp.tool()
def check_department_sla(department_id:str)->dict:
    """Retrieve the SLA for a department."""
    r=requests.get(f"{CRM}/api/sla/{department_id}",headers=HEADERS,timeout=10);r.raise_for_status();return r.json()
@mcp.tool()
def create_service_ticket(complaint_id:str,approval_id:str,department_id:str,priority:str,description:str,response_message:str)->dict:
    """Create a CRM ticket only after server-side verification of human approval."""
    v=requests.get(f"{BACKEND}/internal/approvals/{approval_id}",headers={"X-Internal-Key":KEY},timeout=10);v.raise_for_status()
    a=v.json()
    if a["decision"]!="APPROVE" or a["complaint_id"]!=complaint_id: raise ValueError("Human approval not valid")
    payload={"source_complaint_id":complaint_id,"approval_id":approval_id,"department_id":department_id,
             "priority":priority,"description":description,"response_message":response_message,"idempotency_key":complaint_id}
    r=requests.post(f"{CRM}/api/tickets",json=payload,headers=HEADERS,timeout=15);r.raise_for_status();return r.json()
@mcp.tool()
def check_ticket_status(ticket_id:str)->dict:
    """Read ticket status. This tool cannot close or resolve a ticket."""
    r=requests.get(f"{CRM}/api/tickets/{ticket_id}",headers=HEADERS,timeout=10);r.raise_for_status();return r.json()
if __name__=="__main__":mcp.run(transport="stdio")
