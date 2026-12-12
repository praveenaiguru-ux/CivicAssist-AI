import os, sqlite3, hashlib
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
DB=os.getenv("APP_DATABASE","storage/app.db")
Path(DB).parent.mkdir(parents=True,exist_ok=True)
def connect():
    c=sqlite3.connect(DB,check_same_thread=False); c.row_factory=sqlite3.Row; return c
def init_db():
    with connect() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(user_id TEXT PRIMARY KEY,username TEXT UNIQUE,password_hash TEXT,role TEXT);
        CREATE TABLE IF NOT EXISTS complaints(complaint_id TEXT PRIMARY KEY,masked_text TEXT,ward TEXT,source_channel TEXT,category TEXT DEFAULT 'Unknown',status TEXT DEFAULT 'SUBMITTED',created_at TEXT);
        CREATE TABLE IF NOT EXISTS analyses(complaint_id TEXT PRIMARY KEY,result_json TEXT);
        CREATE TABLE IF NOT EXISTS approvals(approval_id TEXT PRIMARY KEY,complaint_id TEXT,agent_id TEXT,decision TEXT,department_id TEXT,priority TEXT,response_message TEXT,created_at TEXT,crm_ticket_id TEXT);
        CREATE TABLE IF NOT EXISTS audit_logs(log_id INTEGER PRIMARY KEY AUTOINCREMENT,actor_id TEXT,action TEXT,target_id TEXT,outcome TEXT,created_at TEXT);
        """)
        demo_users = [
            ("USR-001", "agent", "agent", os.getenv("AGENT_PASSWORD", "").strip()),
            ("USR-002", "supervisor", "supervisor", os.getenv("SUPERVISOR_PASSWORD", "").strip()),
            ("USR-003", "admin", "admin", os.getenv("ADMIN_PASSWORD", "").strip()),
        ]
        for uid, username, role, password in demo_users:
            if not password: continue
            password_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), username.encode(), 120000).hex()
            c.execute("INSERT OR IGNORE INTO users VALUES(?,?,?,?)", (uid, username, password_hash, role))
