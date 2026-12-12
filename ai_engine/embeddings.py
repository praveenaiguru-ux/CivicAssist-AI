import os
import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from ai_engine.chunking import load_policy_chunks
_client=_policy=_complaints=None
def collections():
    global _client,_policy,_complaints
    if _client is None:
        os.makedirs(os.getenv("CHROMA_PATH","storage/chroma"),exist_ok=True)
        _client=chromadb.PersistentClient(path=os.getenv("CHROMA_PATH","storage/chroma"))
        ef=DefaultEmbeddingFunction()
        _policy=_client.get_or_create_collection("civic_policies",embedding_function=ef)
        _complaints=_client.get_or_create_collection("citizen_complaints",embedding_function=ef)
    return _policy,_complaints
def seed_policies():
    p,_=collections(); chunks=load_policy_chunks(); existing=set(p.get()["ids"])
    new=[x for x in chunks if x["id"] not in existing]
    if new: p.add(ids=[x["id"] for x in new],documents=[x["text"] for x in new],metadatas=[x["metadata"] for x in new])
def add_complaint(cid,text,ward):
    _,c=collections(); c.upsert(ids=[cid],documents=[text],metadatas=[{"ward":ward}])
def search_policies(query,n=4):
    p,_=collections()
    if p.count()==0: return []
    r=p.query(query_texts=[query],n_results=min(n,p.count()))
    return [{"text":d,"document":m.get("document","policy"),"section":m.get("section",""),
             "relevance":round(1/(1+float(dist)),3)}
            for d,m,dist in zip(r["documents"][0],r["metadatas"][0],r["distances"][0])]
def find_duplicates(query,ward,exclude_id=None,threshold=0.35):
    _,c=collections()
    if c.count()==0:return []
    r=c.query(query_texts=[query],n_results=min(5,c.count()),where={"ward":ward})
    return [i for i,d in zip(r["ids"][0],r["distances"][0]) if i!=exclude_id and float(d)<threshold]
