"""Base LLM client."""

from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel, Field


class LLMResponse(BaseModel):
    content: str
    model: str
    tokens_used: int = 0


class LLMClient(ABC):
    def __init__(self, model: str, api_key: str | None = None):
        self.model = model
        self.api_key = api_key

    @abstractmethod
    async def generate(self, prompt: str, system: str | None = None) -> LLMResponse:
        pass
