import uuid
from datetime import datetime,timezone
from fastapi import APIRouter,HTTPException
from mock_crm.database import connect
from mock_crm.schemas import TicketCreate
router=APIRouter()
@router.get("/api/departments")
def departments():
    with connect() as c:return [dict(x) for x in c.execute("SELECT * FROM departments").fetchall()]
@router.get("/api/sla/{did}")
def sla(did):
    with connect() as c:r=c.execute("SELECT s.department_id,s.sla_hours,d.department_name FROM sla_rules s JOIN departments d USING(department_id) WHERE department_id=?",(did,)).fetchone()
    if not r:raise HTTPException(404,"SLA not found")
    return dict(r)
@router.post("/api/tickets")
def create_ticket(b:TicketCreate):
    with connect() as c:
        old=c.execute("SELECT * FROM tickets WHERE source_complaint_id=?",(b.source_complaint_id,)).fetchone()
        if old:return {**dict(old),"success":True,"duplicate_request":True}
        d=c.execute("SELECT department_name FROM departments WHERE department_id=?",(b.department_id,)).fetchone()
        if not d:raise HTTPException(400,"Unknown department")
        tid="CRM-"+uuid.uuid4().hex[:8].upper();now=datetime.now(timezone.utc).isoformat()
        c.execute("INSERT INTO tickets VALUES(?,?,?,?,?,?,?,?)",(tid,b.source_complaint_id,b.department_id,b.priority,b.description,b.response_message,"OPEN",now))
    return {"success":True,"ticket_id":tid,"source_complaint_id":b.source_complaint_id,"assigned_department":d["department_name"],"priority":b.priority,"status":"OPEN","created_at":now}
@router.get("/api/tickets")
def list_tickets():
    with connect() as c:return [dict(x) for x in c.execute("SELECT * FROM tickets ORDER BY created_at DESC").fetchall()]
@router.get("/api/tickets/{tid}")
def get_ticket(tid):
    with connect() as c:r=c.execute("SELECT t.*,d.department_name assigned_department FROM tickets t JOIN departments d USING(department_id) WHERE ticket_id=?",(tid,)).fetchone()
    if not r:raise HTTPException(404,"Ticket not found")
    return dict(r)
