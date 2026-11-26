import uuid
from ..contracts import ChatResult, LLMUnavailable

NO_SOURCE = ("FINpal couldn't find a sufficiently relevant source for your question, so it is outside what "
             "it can answer reliably. Try asking about investing, Irish tax or the Personal Investment Account.")
UNAVAILABLE = "FINpal AI is temporarily unavailable. The Dictionary is still available." # standard messages


class AIOrchestrator:
    def __init__(self, validator, rag, ai, users):
        self.validator, self.rag, self.ai, self.users = validator, rag, ai, users

    def handle(self, user_id, question):
        rid = str(uuid.uuid4())
        q = (question or "").strip()
        if not self.users.exists(user_id):
            return ChatResult("refused", "Unknown user.", rid)

        v = self.validator.check_input(q)
        if not v.ok:
            return ChatResult("refused", v.message, rid)

        passages = self.rag.retrieve(q)
        if not passages:
            return ChatResult("no_source", NO_SOURCE, rid)

        try:
            draft = self.ai.explain(q, passages, self.users.pseudonymise(user_id))
        except LLMUnavailable as e:
            return ChatResult("unavailable", UNAVAILABLE, rid)

        out = self.validator.check_output(draft, passages)
        srcs = [{"n": i, "title": p.title, "url": p.url, "retrieved": p.retrieved, "in_force": p.in_force}
                for i, p in enumerate(passages, 1) if i in draft.source_ids]
        if not out.ok:
            return ChatResult("refused", "FINpal couldn't produce a reliable answer to that. Please rephrase.", rid)
        return ChatResult("answered", draft.text, rid, srcs)