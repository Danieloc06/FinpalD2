class GlossaryStore:
    def __init__(self, path=":memory:"):
        self._terms = {}

    def upsert_many(self, entries):
        for e in entries: # loops through entries
            self._terms[e["term"].lower()] = {"category": "General", **e} # prevents duplicate keys

    def all(self):
        return sorted(self._terms.values(), key=lambda e: e["term"]) # retrieves all glossary terms