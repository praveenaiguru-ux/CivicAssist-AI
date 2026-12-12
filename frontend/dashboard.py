import os, requests, streamlit as st
API=os.getenv("BACKEND_URL","http://localhost:8000")

def headers():
    return {"Authorization":f"Bearer {st.session_state['token']}"} if st.session_state.get("token") else {}

def render_app():
    if not st.session_state.get("token"):
        st.title("CivicAssist AI")
        st.caption("Citizen Request Intelligence, Routing and Response")
        with st.form("login"):
            u=st.text_input("Username","agent")
            p=st.text_input("Password",type="password")
            go=st.form_submit_button("Sign in")
        if go:
            try:
                d=requests.post(f"{API}/api/auth/login",json={"username":u,"password":p},timeout=10).json()
                if "access_token" not in d: st.error(d.get("detail","Login failed"))
                else:
                    st.session_state["token"]=d["access_token"]; st.session_state["user"]=d["user"]; st.rerun()
            except Exception as e: st.error(str(e))
        return
    st.sidebar.write(f"{st.session_state['user']['username']} · {st.session_state['user']['role']}")
    if st.sidebar.button("Sign out"): st.session_state.clear(); st.rerun()
    page=st.sidebar.radio("Pages",["Dashboard","Submit complaint","Review & approve"])
    st.title("CivicAssist AI")
    if page=="Dashboard":
        try:
            d=requests.get(f"{API}/api/dashboard/metrics",headers=headers(),timeout=10).json()
            a,b,c,e=st.columns(4); a.metric("Complaints",d["complaints"]); b.metric("Pending review",d["pending_review"])
            c.metric("CRM tickets",d["crm_tickets"]); e.metric("Potential duplicates",d["duplicates"])
            st.subheader("Recent complaints")
            st.dataframe(d["recent"],use_container_width=True)
        except Exception as e: st.error(str(e))
    elif page=="Submit complaint":
        with st.form("new"):
            text=st.text_area("Complaint",height=130,placeholder="Garbage has not been collected for four days in Ward 12.")
            ward=st.text_input("Ward / area","Ward 12")
            channel=st.selectbox("Channel",["Web Portal","Email","Call Centre","Social Media"])
            go=st.form_submit_button("Submit complaint")
        if go:
            try:
                r=requests.post(f"{API}/api/complaints",headers=headers(),json={"complaint_text":text,"ward":ward,"source_channel":channel},timeout=15)
                r.raise_for_status(); st.success(f"Submitted: {r.json()['complaint_id']}")
            except Exception as e: st.error(str(e))
    else:
        try:
            rows=requests.get(f"{API}/api/complaints",headers=headers(),timeout=10).json()
            if not rows: st.info("Submit a complaint first."); return
            opts={f"{x['complaint_id']} | {x['category']} | {x['status']}":x["complaint_id"] for x in rows}
            cid=opts[st.selectbox("Complaint",list(opts))]
            if st.button("Analyze complaint",type="primary"):
                r=requests.post(f"{API}/api/complaints/{cid}/analyze",headers=headers(),timeout=90); r.raise_for_status()
                st.session_state[f"analysis_{cid}"]=r.json()
            detail=requests.get(f"{API}/api/complaints/{cid}",headers=headers(),timeout=10).json()
            result=st.session_state.get(f"analysis_{cid}") or detail.get("analysis")
            st.write("**Masked complaint:**",detail["masked_text"])
            if result:
                a,b,c=st.columns(3); a.metric("Category",result["category"]); b.metric("Priority",result["priority"])
                c.metric("Confidence estimate",f"{result['confidence_score']:.0%}")
                st.write("**Department:**",result["department_name"])
                st.write("**Reason:**",result["reason"])
                st.write("**Urgency / SLA:**",result["urgency"],"/",result["sla_hours"],"hours")
                st.write("**RAG sources:**")
                for s in result["rag_sources"]: st.write(f"- {s['document']} · {s['section']} · relevance {s['relevance']}")
                if result["duplicate_detected"]: st.warning("Potential similar complaints: "+", ".join(result["similar_complaint_ids"]))
                response=st.text_area("Edit response",result["draft_response"],key=f"resp-{cid}")
                dept=st.text_input("Department ID",result["department_id"],key=f"dept-{cid}")
                priorities=["Low","Medium","High","Critical"]
                priority=st.selectbox("Priority",priorities,index=priorities.index(result["priority"]),key=f"prio-{cid}")
                x,y=st.columns(2)
                if x.button("Approve and create CRM ticket",type="primary"):
                    r=requests.post(f"{API}/api/approvals",headers=headers(),json={"complaint_id":cid,"decision":"APPROVE","approved_department_id":dept,"approved_priority":priority,"edited_response":response},timeout=60)
                    if r.ok: st.success("CRM ticket created: "+r.json().get("ticket_id",""))
                    else: st.error(r.text)
                if y.button("Reject recommendation"):
                    r=requests.post(f"{API}/api/approvals",headers=headers(),json={"complaint_id":cid,"decision":"REJECT"},timeout=20)
                    if r.ok: st.warning("Rejected. No CRM ticket created.")
                    else: st.error(r.text)
        except Exception as e: st.error(str(e))
