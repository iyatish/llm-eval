from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class CompletionResponse:
    text: str
    model: str
    input_tokens: int
    output_tokens: int


class BaseProvider(ABC):
    @abstractmethod
    def complete(self, prompt: str, model: str, **kwargs) -> CompletionResponse: ...
