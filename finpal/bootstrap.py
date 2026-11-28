from dataclasses import dataclass
from .config import Settings
from .audit_log import AuditLog
from .ai_orchestrator import AIOrchestrator
from .dictionary import Dictionary
from .finpal_ai import FinpalAI, build_provider
from .glossary_store import GlossaryStore
from .identity_provider import MockIdentityProvider
from .ingestion import ingest
from .rag_service import RagService
from .user_management import UserManagement
from .validation import Validator
from .vector_store import LocalVectorStore


@dataclass
class System:
    orchestrator: AIOrchestrator
    dictionary: Dictionary
    users: UserManagement
    identity: MockIdentityProvider
    audit: AuditLog
    ingestion_report: dict


def build_system(settings=None, provider=None):
    s = settings or Settings.from_env()
    store, glossary, audit = LocalVectorStore(), GlossaryStore(s.glossary_db), AuditLog(s.audit_db) # create storage components
    report = ingest(s.kb_dir, store, glossary) # ingests knowledge base
    users = UserManagement()
    orch = AIOrchestrator(Validator(s.max_question_chars), RagService(store),
                          FinpalAI(provider or build_provider(s)), users, audit) # creates the AI orchestrator
    return System(orch, Dictionary(glossary), users, MockIdentityProvider(), audit, report) # returns system object