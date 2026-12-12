import os,sys,json,uuid,hashlib
from datetime import datetime,timezone,timedelta
from pathlib import Path
from contextlib import asynccontextmanager
import jwt
from dotenv import load_dotenv
from fastapi import FastAPI,Depends,HTTPException,Header
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from backend.database import init_db,connect
from backend.schemas import LoginRequest,ComplaintCreate,ApprovalRequest
from security.pii_masking import mask_pii
from security.guardrails import validate_complaint
from security.permissions import require_roles
from ai_engine.embeddings import seed_policies,add_complaint
from ai_engine.rag import retrieve_context
from ai_engine.classifier import analyze as analyze_text
from ai_engine.duplicate_detection import detect_duplicates
load_dotenv()
JWT_SECRET=os.getenv("JWT_SECRET","change-me")
INTERNAL_KEY=os.getenv("INTERNAL_API_KEY","change-internal")
CRM=os.getenv("CRM_API_URL","http://localhost:8001")
bearer=HTTPBearer()
@asynccontextmanager
async def lifespan(app):
    Path("storage").mkdir(exist_ok=True);init_db();seed_policies();yield
app=FastAPI(title="CivicAssist API",lifespan=lifespan)
def audit(actor,action,target,outcome):
    with connect() as c:c.execute("INSERT INTO audit_logs(actor_id,action,target_id,outcome,created_at) VALUES(?,?,?,?,?)",(actor,action,target,outcome,datetime.now(timezone.utc).isoformat()))
def user_from_token(cred:HTTPAuthorizationCredentials=Depends(bearer)):
    try:
        p=jwt.decode(cred.credentials,JWT_SECRET,algorithms=["HS256"])
        return {"user_id":p["sub"],"username":p["username"],"role":p["role"]}
    except Exception:raise HTTPException(401,"Invalid or expired token")
def pwd_hash(p,u):return hashlib.pbkdf2_hmac("sha256",p.encode(),u.encode(),120000).hex()
@app.get("/api/health")
def health():return {"status":"ok","service":"civicassist-backend"}
@app.post("/api/auth/login")
def login(b:LoginRequest):
    with connect() as c:r=c.execute("SELECT * FROM users WHERE username=?",(b.username,)).fetchone()
    if not r or pwd_hash(b.password,b.username)!=r["password_hash"]:raise HTTPException(401,"Incorrect username/password")
    exp=datetime.now(timezone.utc)+timedelta(minutes=int(os.getenv("JWT_EXPIRY_MINUTES","480")))
    token=jwt.encode({"sub":r["user_id"],"username":r["username"],"role":r["role"],"exp":exp},JWT_SECRET,algorithm="HS256")
    return {"access_token":token,"token_type":"bearer","user":{"user_id":r["user_id"],"username":r["username"],"role":r["role"]}}
@app.post("/api/complaints")
def submit(b:ComplaintCreate,u=Depends(user_from_token)):
    ok,msg=validate_complaint(b.complaint_text)
    if not ok:raise HTTPException(400,msg)
    masked=mask_pii(b.complaint_text);cid="CIT-"+uuid.uuid4().hex[:8].upper()
    with connect() as c:c.execute("INSERT INTO complaints(complaint_id,masked_text,ward,source_channel,created_at) VALUES(?,?,?,?,?)",(cid,masked,b.ward,b.source_channel,datetime.now(timezone.utc).isoformat()))
    add_complaint(cid,masked,b.ward);audit(u["user_id"],"COMPLAINT_SUBMITTED",cid,"SUCCESS")
    return {"complaint_id":cid,"status":"SUBMITTED","masked_text":masked}
@app.get("/api/complaints")
def list_complaints(u=Depends(user_from_token)):
    with connect() as c:rows=c.execute("SELECT complaint_id,category,status,ward,created_at FROM complaints ORDER BY created_at DESC").fetchall()
    return [dict(x) for x in rows]
@app.get("/api/complaints/{cid}")
def get_complaint(cid:str,u=Depends(user_from_token)):
    with connect() as c:
        row=c.execute("SELECT * FROM complaints WHERE complaint_id=?",(cid,)).fetchone()
        a=c.execute("SELECT result_json FROM analyses WHERE complaint_id=?",(cid,)).fetchone()
    if not row:raise HTTPException(404,"Complaint not found")
    d=dict(row);d["analysis"]=json.loads(a["result_json"]) if a else None;return d
@app.post("/api/complaints/{cid}/analyze")
def analyze(cid:str,u=Depends(user_from_token)):
    with connect() as c:row=c.execute("SELECT * FROM complaints WHERE complaint_id=?",(cid,)).fetchone()
    if not row:raise HTTPException(404,"Complaint not found")
    sources=retrieve_context(row["masked_text"]);result=analyze_text(row["masked_text"],sources)
    duplicates=detect_duplicates(row["masked_text"],row["ward"],cid)
    result.update({"complaint_id":cid,"rag_sources":[{"document":s["document"],"section":s["section"],"relevance":s["relevance"]} for s in sources],
                   "duplicate_detected":bool(duplicates),"similar_complaint_ids":duplicates,"requires_human_review":True})
    if result["confidence_score"]<0.60:result["reason"]+=" Low confidence: manual review required."
    with connect() as c:
        c.execute("INSERT OR REPLACE INTO analyses VALUES(?,?)",(cid,json.dumps(result)))
        c.execute("UPDATE complaints SET category=?,status='PENDING_REVIEW' WHERE complaint_id=?",(result["category"],cid))
    audit(u["user_id"],"AI_ANALYSIS",cid,"SUCCESS");return result
async def mcp_call(name,args):
    params=StdioServerParameters(command=sys.executable,args=["-m","mcp_server.server"],
      env={**os.environ,"CRM_API_URL":CRM,"BACKEND_URL":"http://127.0.0.1:8000","INTERNAL_API_KEY":INTERNAL_KEY})
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize();res=await session.call_tool(name,arguments=args)
            if res.isError:raise RuntimeError(str(res.content))
            for item in res.content:
                if getattr(item,"text",None):
                    try:return json.loads(item.text)
                    except Exception:return {"result":item.text}
            return {}
@app.post("/api/approvals")
async def approval(b:ApprovalRequest,u=Depends(user_from_token)):
    require_roles(u,"agent","supervisor","admin")
    with connect() as c:
        complaint=c.execute("SELECT * FROM complaints WHERE complaint_id=?",(b.complaint_id,)).fetchone()
        ar=c.execute("SELECT result_json FROM analyses WHERE complaint_id=?",(b.complaint_id,)).fetchone()
    if not complaint or not ar:raise HTTPException(404,"Complaint/analysis not found")
    aid="APR-"+uuid.uuid4().hex[:10].upper()
    if b.decision=="REJECT":
        with connect() as c:
            c.execute("INSERT INTO approvals VALUES(?,?,?,?,?,?,?,?,?)",(aid,b.complaint_id,u["user_id"],"REJECT",None,None,None,datetime.now(timezone.utc).isoformat(),None))
            c.execute("UPDATE complaints SET status='REJECTED' WHERE complaint_id=?",(b.complaint_id,))
        audit(u["user_id"],"HUMAN_REJECTED",b.complaint_id,"SUCCESS");return {"decision":"REJECT","approval_id":aid,"ticket_id":None}
    a=json.loads(ar["result_json"]);dept=b.approved_department_id or a["department_id"];priority=b.approved_priority or a["priority"];response=b.edited_response or a["draft_response"]
    with connect() as c:c.execute("INSERT INTO approvals VALUES(?,?,?,?,?,?,?,?,?)",(aid,b.complaint_id,u["user_id"],"APPROVE",dept,priority,response,datetime.now(timezone.utc).isoformat(),None))
    audit(u["user_id"],"HUMAN_APPROVED",b.complaint_id,"SUCCESS")
    try:
        ticket=await mcp_call("create_service_ticket",{"complaint_id":b.complaint_id,"approval_id":aid,"department_id":dept,"priority":priority,"description":complaint["masked_text"],"response_message":response})
        with connect() as c:
            c.execute("UPDATE approvals SET crm_ticket_id=? WHERE approval_id=?",(ticket.get("ticket_id"),aid))
            c.execute("UPDATE complaints SET status='TICKET_CREATED' WHERE complaint_id=?",(b.complaint_id,))
        audit(u["user_id"],"CRM_TICKET_CREATED",b.complaint_id,"SUCCESS");return {"decision":"APPROVE","approval_id":aid,**ticket}
    except Exception as e:
        audit(u["user_id"],"CRM_CREATE_FAILED",b.complaint_id,str(e)[:200]);raise HTTPException(502,f"MCP/CRM failed: {e}")
@app.get("/internal/approvals/{aid}")
def verify_approval(aid:str,x_internal_key:str=Header(default="")):
    if x_internal_key!=INTERNAL_KEY:raise HTTPException(403,"Internal authorization failed")
    with connect() as c:r=c.execute("SELECT approval_id,complaint_id,decision,department_id,priority FROM approvals WHERE approval_id=?",(aid,)).fetchone()
    if not r:raise HTTPException(404,"Approval not found")
    return dict(r)
@app.get("/api/dashboard/metrics")
def metrics(u=Depends(user_from_token)):
    with connect() as c:
        total=c.execute("SELECT COUNT(*) n FROM complaints").fetchone()["n"]
        pending=c.execute("SELECT COUNT(*) n FROM complaints WHERE status='PENDING_REVIEW'").fetchone()["n"]
        tickets=c.execute("SELECT COUNT(*) n FROM approvals WHERE crm_ticket_id IS NOT NULL").fetchone()["n"]
        dup=c.execute("SELECT COUNT(*) n FROM analyses WHERE result_json LIKE '%duplicate_detected%true%'").fetchone()["n"]
        recent=c.execute("SELECT complaint_id,category,status,ward FROM complaints ORDER BY created_at DESC LIMIT 10").fetchall()
    return {"complaints":total,"pending_review":pending,"crm_tickets":tickets,"duplicates":dup,"recent":[dict(x) for x in recent]}
