import sys
from pathlib import Path

__path__ = [str(Path(__file__).resolve().parent)]
for p in sys.path:
    if p and ("site-packages" in p or "dist-packages" in p):
        candidate = Path(p) / "defog" / "llm" / "providers"
        if candidate.is_dir():
            __path__.append(str(candidate))
            break

from .base import BaseLLMProvider, LLMResponse
from .anthropic_provider import AnthropicProvider
from .openai_provider import OpenAIProvider
from .gemini_provider import GeminiProvider
from .openrouter_provider import OpenRouterProvider
from .deepseek_provider import DeepSeekProvider

__all__ = [
    "BaseLLMProvider",
    "LLMResponse",
    "AnthropicProvider",
    "OpenAIProvider",
    "GeminiProvider",
    "OpenRouterProvider",
    "DeepSeekProvider",
]
