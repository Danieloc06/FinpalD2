from ..contracts import Draft, LLMUnavailable

PROMPT_VERSION = "v0"


class MockLLM: # Stand-in for a real model: pastes the top retrieved passage and cites it as [1].
    name = "mock"

    def __init__(self, fail=False):
        self.fail, self.calls = fail, 0

    def generate(self, question, passages, context):
        self.calls += 1
        if self.fail:
            raise LLMUnavailable("mock outage")
        return Draft(f"{passages[0].text} [1]", [1], model="mock", prompt_version=PROMPT_VERSION)


def build_provider(settings): # read its API key from .env, and return it here when settings.llm_provider matches.
    return MockLLM()