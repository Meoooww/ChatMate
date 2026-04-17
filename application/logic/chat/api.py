from abc import ABC, abstractmethod

from entity.model.chat_message import ChatMessage
from entity.model.progress import Progress
from entity.param import CompletionsParam


class Api(ABC):
    @abstractmethod
    def completions(self, req: CompletionsParam) -> list[ChatMessage]:
        raise NotImplementedError

    @abstractmethod
    def summary(self, session_id: str) -> Progress:
        raise NotImplementedError
