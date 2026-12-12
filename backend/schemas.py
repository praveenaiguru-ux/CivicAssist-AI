from pydantic import BaseModel, Field
from typing import Optional, Literal
class LoginRequest(BaseModel):
    username:str
    password:str
class ComplaintCreate(BaseModel):
    complaint_text:str=Field(min_length=8,max_length=4000)
    ward:str=Field(min_length=1,max_length=80)
    source_channel:str="Web Portal"
class ApprovalRequest(BaseModel):
    complaint_id:str
    decision:Literal["APPROVE","REJECT"]
    approved_department_id:Optional[str]=None
    approved_priority:Optional[Literal["Low","Medium","High","Critical"]]=None
    edited_response:Optional[str]=None
