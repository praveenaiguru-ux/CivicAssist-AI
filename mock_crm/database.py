import os,sqlite3
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
DB=os.getenv("CRM_DATABASE","storage/crm.db")
Path(DB).parent.mkdir(parents=True,exist_ok=True)
DEPTS=[("DEPT-001","Municipal Sanitation","Sanitation"),("DEPT-002","Water Supply Department","Water Supply"),
("DEPT-003","Electricity Department","Electricity"),("DEPT-004","Road Maintenance Department","Road Maintenance"),
("DEPT-005","Public Safety Department","Public Safety")]
SLAS=[("DEPT-001",24),("DEPT-002",12),("DEPT-003",24),("DEPT-004",72),("DEPT-005",1)]
def connect():
    c=sqlite3.connect(DB,check_same_thread=False);c.row_factory=sqlite3.Row;return c
def init_db():
    with connect() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS departments(department_id TEXT PRIMARY KEY,department_name TEXT,category TEXT);
        CREATE TABLE IF NOT EXISTS sla_rules(department_id TEXT PRIMARY KEY,sla_hours INTEGER);
        CREATE TABLE IF NOT EXISTS tickets(ticket_id TEXT PRIMARY KEY,source_complaint_id TEXT UNIQUE,department_id TEXT,priority TEXT,description TEXT,response_message TEXT,status TEXT,created_at TEXT);
        """)
        c.executemany("INSERT OR IGNORE INTO departments VALUES(?,?,?)",DEPTS)
        c.executemany("INSERT OR IGNORE INTO sla_rules VALUES(?,?)",SLAS)
