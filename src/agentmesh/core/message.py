"""Message primitives for inter-agent communication."""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any, Optional
from uuid import uuid4

from pydantic import BaseModel, Field


class MessageType(str, Enum):
    """Types of messages agents can exchange."""

    TASK = "task"
    RESPONSE = "response"
    DEBATE = "debate"
    EVIDENCE = "evidence"
    QUESTION = "question"
    ANSWER = "answer"
    DELEGATE = "delegate"
    RESULT = "result"
    CRITIQUE = "critique"
    CONSENSUS = "consensus"
    VOTE = "vote"
    SYSTEM = "system"


class Message(BaseModel):
    """A message passed between agents in the swarm."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    sender: str = Field(..., description="Agent ID of sender")
    recipient: Optional[str] = Field(None, description="Target agent ID, None = broadcast")
    type: MessageType = Field(..., description="Message type")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: dict[str, Any] = Field(default_factory=dict)
    thread_id: Optional[str] = Field(None)
    reply_to: Optional[str] = Field(None)

    def reply(self, content: str, sender: str, msg_type: MessageType = MessageType.RESPONSE) -> "Message":
        """Create a reply to this message."""
        return Message(
            sender=sender,
            recipient=self.sender,
            type=msg_type,
            content=content,
            thread_id=self.thread_id or self.id,
            reply_to=self.id,
        )


class Thread(BaseModel):
    """A conversation thread between agents."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    topic: str = Field(...)
    messages: list[Message] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    closed: bool = Field(default=False)

    def add_message(self, message: Message) -> None:
        if not message.thread_id:
            message.thread_id = self.id
        self.messages.append(message)

    @property
    def message_count(self) -> int:
        return len(self.messages)

    @property
    def participants(self) -> set[str]:
        return {m.sender for m in self.messages}
