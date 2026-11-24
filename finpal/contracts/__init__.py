from dataclasses import dataclass, field
from typing import Protocol

DISCLAIMER = "FINpal is AI and can make mistakes. This is not investment advice."


class LLMUnavailable(Exception):
    """Raised by any LLM provider when the model cannot be reached or returns nothing usable."""

@dataclass(frozen=True)
class Passage:
    doc_id: str
    title: str
    text: str
    url: str
    retrieved: str
    score: float = 0.0
    in_force: bool = True


@dataclass
class Draft:
    text: str
    source_ids: list  # 1-based indices into the passage list given to the LLM
    model: str = ""
    prompt_version: str = ""


@dataclass
class Verdict:
    ok: bool
    code: str = "ok"  # ok | empty | too_long | injection | advice | bad_output
    message: str = ""


@dataclass
class ChatResult:
    status: str  # answered | refused | no_source | unavailable
    message: str
    request_id: str
    sources: list = field(default_factory=list)
    disclaimer: str = DISCLAIMER

    def to_dict(self):
        return self.__dict__.copy()

class LLMProvider(Protocol): # The ONE interface behind which the LLM sits (D1: provider-neutral wrapper).
    name: str

    def generate(self, question: str, passages: list, context: dict) -> Draft: ...

class VectorStore(Protocol):
    def upsert_document(self, meta: dict, chunks: list, content_hash: str) -> None: ...
    def document_hash(self, doc_id: str): ...
    def search(self, query: str, k: int = 3) -> list: ...
    def count(self) -> int: ...