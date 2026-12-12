from pydantic import BaseModel
class TicketCreate(BaseModel):
    source_complaint_id:str
    approval_id:str
    department_id:str
    priority:str
    description:str
    response_message:str
    idempotency_key:str
