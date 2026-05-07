from .anthropic import AnthropicProvider
from .base import BaseProvider
from .openai import OpenAIProvider

_REGISTRY: dict[str, type[BaseProvider]] = {
    "anthropic": AnthropicProvider,
    "openai": OpenAIProvider,
}


def get_provider(name: str) -> BaseProvider:
    if name not in _REGISTRY:
        raise ValueError(f"Unknown provider '{name}'. Available: {list(_REGISTRY)}")
    return _REGISTRY[name]()


__all__ = ["get_provider", "BaseProvider", "AnthropicProvider", "OpenAIProvider"]
