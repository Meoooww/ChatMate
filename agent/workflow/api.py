from abc import ABC, abstractmethod

from entity.model.chat_message import ChatMessage


class Runner(ABC):
    @abstractmethod
    def run(self, *, user_name: str, action: str, user_input: str, history: list[dict[str, str]]) -> list[ChatMessage]:
        raise NotImplementedError
