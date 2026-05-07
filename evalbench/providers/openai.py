import os

from .base import BaseProvider, CompletionResponse


class OpenAIProvider(BaseProvider):
    def __init__(self) -> None:
        import openai

        self._client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

    def complete(self, prompt: str, model: str, **kwargs) -> CompletionResponse:
        response = self._client.chat.completions.create(
            model=model,
            max_tokens=kwargs.get("max_tokens", 1024),
            messages=[{"role": "user", "content": prompt}],
        )
        choice = response.choices[0]
        return CompletionResponse(
            text=choice.message.content,
            model=response.model,
            input_tokens=response.usage.prompt_tokens,
            output_tokens=response.usage.completion_tokens,
        )
