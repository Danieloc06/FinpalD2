from datetime import datetime, timezone


class AuditLog:
    def __init__(self, path=":memory:"):
        self._rows = []

    def record(self, request_id, event_type, user_id, question, sources=None, answer="",
               model="", prompt_version="", detail=""):
        self._rows.append({"request_id": request_id, "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                           "event_type": event_type, "user_id": user_id, "question": question, "sources": sources or [],
                           "answer": answer, "model": model, "prompt_version": prompt_version, "detail": detail}) #adds details to list

    def entries(self, event_type=None):
        return [r for r in self._rows if event_type in (None, r["event_type"])] # retrieve audit records + option to filter