import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from mock_crm.database import init_db
from mock_crm.routes import router
@asynccontextmanager
async def lifespan(app):
    init_db()
    yield
app=FastAPI(title="CivicAssist Mock Municipal CRM",lifespan=lifespan)
app.include_router(router)
@app.middleware("http")
async def protect_crm_api(request: Request, call_next):
    if request.url.path.startswith("/api/") and request.url.path != "/api/health":
        expected=os.getenv("CRM_API_KEY","")
        supplied=request.headers.get("X-CRM-API-Key","")
        if not expected or supplied != expected:
            return JSONResponse(status_code=401,content={"detail":"CRM service authentication failed"})
    return await call_next(request)
@app.get("/api/health")
def health():
    return {"status":"ok","service":"mock-crm"}
