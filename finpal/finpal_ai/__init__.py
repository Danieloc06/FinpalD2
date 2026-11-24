from .providers import MockLLM, build_provider  # noqa: F401


class FinpalAI:
    def __init__(self, provider):
        self._provider = provider

    def explain(self, question, passages, context):
        return self._provider.generate(question, passages, context)