class Dictionary:
    def __init__(self, glossary):
        self._g = glossary

    def lookup(self, term):
        t = (term or "").strip().lower()# cleans input
        return next((e for e in self._g.all() if e["term"].lower() == t), None) # finds exact glossary match

    def search(self, query=""):
        q = (query or "").strip().lower()
        return [e for e in self._g.all() if q in e["term"].lower() or q in e["definition"].lower()] # searches for partial matches in glossary terms and definitions