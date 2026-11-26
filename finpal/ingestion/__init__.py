import hashlib, json
from pathlib import Path


def ingest(kb_dir, vector_store, glossary):
    loaded = []
    for path in sorted(Path(kb_dir).glob("*.json")): # locates all files in knowledge-base directory and loops through
        doc = json.loads(path.read_text(encoding="utf-8")) # converts json file to dictionary
        h = hashlib.sha256(path.read_bytes()).hexdigest() # generates hash
        meta = {k: doc[k] for k in ("id", "title", "url", "retrieved")} | {"in_force": doc.get("in_force", True)}
        vector_store.upsert_document(meta, [p.strip() for p in doc["text"].split("\n\n") if p.strip()], h) # sends processed document to vector store
        glossary.upsert_many([{**g, "source_name": doc["title"], "source_url": doc["url"]} for g in doc.get("glossary", [])]) # sends processed document to glossary
        loaded.append(doc["id"])
    return {"added": loaded}