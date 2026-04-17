from abc import ABC, abstractmethod


class AgentProvider(ABC):
    @abstractmethod
    def generate(self, system_prompt: str, messages: list[dict[str, str]]) -> str:
        raise NotImplementedError
