import os
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_dotenv(path=ROOT / ".env"):
    if path.exists(): # checks that .env exists
        for line in path.read_text().splitlines():
            line = line.strip() # reads, splits text into lines, and removes whitespace.
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip()) # only lines satisfying conditions are processed


@dataclass
class Settings:
    kb_dir: str = str(ROOT / "data" / "knowledge_base")
    audit_db: str = str(ROOT / "data" / "audit.db")
    glossary_db: str = ":memory:" # in-memory database *not persistent*
    llm_provider: str = "mock" # mock | gemini
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.0-flash"
    max_question_chars: int = 500

    @classmethod
    def from_env(cls):
        _load_dotenv() # loads .env file into environment
        e = os.environ.get
        return cls(
            kb_dir=e("KB_DIR", cls.kb_dir), audit_db=e("AUDIT_DB", cls.audit_db),
            llm_provider=e("LLM_PROVIDER", cls.llm_provider),
            gemini_api_key=e("GEMINI_API_KEY", ""), gemini_model=e("GEMINI_MODEL", cls.gemini_model),
        ) # creates and returns settings object