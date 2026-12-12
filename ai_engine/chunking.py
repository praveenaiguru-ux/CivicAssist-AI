from pathlib import Path
def chunk_text(text,chunk_words=110,overlap_words=20):
    words=text.split(); chunks=[]; start=0
    while start<len(words):
        end=min(len(words),start+chunk_words); chunks.append(" ".join(words[start:end]))
        if end==len(words): break
        start=max(start+1,end-overlap_words)
    return chunks
def load_policy_chunks(folder="knowledge_base"):
    out=[]
    for p in Path(folder).glob("*.txt"):
        for i,ch in enumerate(chunk_text(p.read_text(encoding="utf-8"))):
            out.append({"id":f"{p.stem}-{i}","text":ch,"metadata":{"document":p.name,"section":f"Chunk {i+1}"}})
    return out
