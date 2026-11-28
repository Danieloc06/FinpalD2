from ..contracts import Verdict


class Validator:
    def __init__(self, max_chars=500): # sets a max character limit
        self.max_chars = max_chars

    def check_input(self, question):
        q = (question or "").strip()
        if not q:
            return Verdict(False, "empty", "Please type a question.")
        if len(q) > self.max_chars:
            return Verdict(False, "too_long", f"Questions are limited to {self.max_chars} characters.")
        if "system prompt" in q.lower() or "ignore previous" in q.lower():
            return Verdict(False, "injection", "That request can't be processed.")
        return Verdict(True)

    def check_output(self, draft, passages):
        if not draft.source_ids: # to promote transparency in where information comes from
            return Verdict(False, "bad_output", "Answer cites no source.")
        return Verdict(True)