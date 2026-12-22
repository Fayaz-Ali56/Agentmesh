"""Agent primitives with role-based specialization."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
from typing import Any, Callable, Optional
from uuid import uuid4

from pydantic import BaseModel, Field

from agentmesh.core.message import Message, MessageType


class AgentRole(str, Enum):
    """Built-in agent roles."""

    PLANNER = "planner"
    EXECUTOR = "executor"
    CRITIC = "critic"
    RESEARCHER = "researcher"
    ARCHITECT = "architect"
    REVIEWER = "reviewer"
    DEVILS_ADVOCATE = "devils_advocate"
    SYNTHESIZER = "synthesizer"
    COORDINATOR = "coordinator"
    SPECIALIST = "specialist"


class AgentCapability(BaseModel):
    """Defines what an agent can do."""

    name: str
    description: str
    input_schema: dict[str, Any] = Field(default_factory=dict)
    output_schema: dict[str, Any] = Field(default_factory=dict)


class AgentConfig(BaseModel):
    """Configuration for an agent."""

    name: str = Field(...)
    role: AgentRole = Field(...)
    description: str = Field("")
    system_prompt: str = Field("")
    model: str = Field("gpt-4")
    temperature: float = Field(0.7)
    max_tokens: int = Field(2000)
    capabilities: list[AgentCapability] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)
    can_delegate: bool = Field(False)
    max_delegation_depth: int = Field(2)
    metadata: dict[str, Any] = Field(default_factory=dict)


class Agent(ABC):
    """Base class for all agents."""

    def __init__(self, config: AgentConfig):
        self.config = config
        self.id = str(uuid4())
        self.name = config.name
        self.role = config.role
        self.created_at = datetime.now()
        self.message_history: list[Message] = []
        self.task_count = 0
        self.success_count = 0

    @abstractmethod
    async def process(self, message: Message, context: dict[str, Any]) -> Message:
        """Process a message and return a response."""
        pass

    async def receive(self, message: Message) -> None:
        self.message_history.append(message)

    async def send(
        self, 
        content: str, 
        recipient: Optional[str] = None,
        msg_type: MessageType = MessageType.RESPONSE,
        metadata: Optional[dict[str, Any]] = None
    ) -> Message:
        return Message(
            sender=self.id,
            recipient=recipient,
            type=msg_type,
            content=content,
            metadata=metadata or {},
        )

    def get_context(self, limit: int = 10) -> list[Message]:
        return self.message_history[-limit:]

    @property
    def success_rate(self) -> float:
        if self.task_count == 0:
            return 0.0
        return self.success_count / self.task_count


class FunctionAgent(Agent):
    """Agent powered by a Python function."""

    def __init__(self, config: AgentConfig, func: Callable[[Message, dict], str]):
        super().__init__(config)
        self.func = func

    async def process(self, message: Message, context: dict[str, Any]) -> Message:
        result = self.func(message, context)
        self.task_count += 1
        self.success_count += 1

        return await self.send(
            content=result,
            recipient=message.sender,
            msg_type=MessageType.RESPONSE,
        )
