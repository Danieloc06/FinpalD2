import uuid
from ..contracts import ChatResult, LLMUnavailable

NO_SOURCE = ("FINpal couldn't find a sufficiently relevant source for your question, so it is outside what "
             "it can answer reliably. Try asking about investing, Irish tax or the Personal Investment Account.")
UNAVAILABLE = "FINpal AI is temporarily unavailable. The Dictionary is still available." # standard messages


class AIOrchestrator:
    def __init__(self, validator, rag, ai, users, audit):
        self.validator, self.rag, self.ai, self.users, self.audit = validator, rag, ai, users, audit

    def handle(self, user_id, question):# processes a users query from submission to response
        rid = str(uuid.uuid4()) # allows tracking in audit log
        q = (question or "").strip()
        if not self.users.exists(user_id):
            self.audit.record(rid, "rejected", str(user_id), q, detail="unknown_user")
            return ChatResult("refused", "Unknown user.", rid) # rejects if no account, logs in audit

        v = self.validator.check_input(q) # calls the validator
        if not v.ok:
            kind = "security_incident" if v.code == "injection" else "rejected"
            self.audit.record(rid, kind, user_id, q, detail=v.code)
            return ChatResult("refused", v.message, rid) # message displays if "passages" is empty

        passages = self.rag.retrieve(q) # response now - the data retrieved from knowledge base
        if not passages:
            self.audit.record(rid, "no_source", user_id, q)
            return ChatResult("no_source", NO_SOURCE, rid) # message displays if "passages" is empty

        try:
            draft = self.ai.explain(q, passages, self.users.pseudonymise(user_id)) # creates a draft with the query, the response and the pseudonymised user id
        except LLMUnavailable as e:
            self.audit.record(rid, "unavailable", user_id, q, detail=str(e))
            return ChatResult("unavailable", UNAVAILABLE, rid) # if the LLM is unavailable, message + logged

        out = self.validator.check_output(draft, passages) # calls validator method to check output
        srcs = [{"n": i, "title": p.title, "url": p.url, "retrieved": p.retrieved, "in_force": p.in_force}
                for i, p in enumerate(passages, 1) if i in draft.source_ids]
        if not out.ok:
            self.audit.record(rid, "output_rejected", user_id, q, srcs, draft.text, draft.model, draft.prompt_version, out.message)
            return ChatResult("refused", "FINpal couldn't produce a reliable answer to that. Please rephrase.", rid) # error message if validation fails
        self.audit.record(rid, "answered", user_id, q, srcs, draft.text, draft.model, draft.prompt_version)  # logged
        return ChatResult("answered", draft.text, rid, srcs) # where the input and query pass all checks