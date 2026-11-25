import re
from ..contracts import Passage

_STOP = {"what", "is", "the", "a", "an", "of", "to", "in", "how", "does", "do", "are", "i", "me", "my", "can", "about"}
# stop words, cut out common words, highlight keywords

def _words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in _STOP} # normalises words not in "stop list" to lowercase, extracts without punctuation


class LocalVectorStore:
    def __init__(self, min_overlap=0.5):
        self.min_overlap, self._chunks, self._hashes = min_overlap, [], {} # empty list and dictionary

    def upsert_document(self, meta, chunks, content_hash):
        self._chunks = [c for c in self._chunks if c[0]["id"] != meta["id"]] # prevents duplicate of outdated chunks
        self._chunks += [(meta, t) for t in chunks]
        self._hashes[meta["id"]] = content_hash

    def document_hash(self, doc_id):
        return self._hashes.get(doc_id) # receives hash associated with ID

    def count(self):
        return len(self._chunks) # returns number of stored document chunks

    def search(self, query, k=3): # performs retrieval for RAG system
        q = _words(query) # calls words function
        if not q:
            return []
        scored = [(len(q & _words(t)) / len(q), m, t) for m, t in self._chunks] # calculates relevance score
        hits = sorted((s for s in scored if s[0] >= self.min_overlap), key=lambda s: -s[0])[:k] # filters and ranks results, any score below 0.5 excluded
        return [Passage(m["id"], m["title"], t, m["url"], m["retrieved"], round(s, 3), m.get("in_force", True))
                for s, m, t in hits] # converts retrieved chunks into passage objects