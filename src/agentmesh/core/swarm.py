"""Swarm: A collection of agents working together."""

from __future__ import annotations

import asyncio
from datetime import datetime
from enum import Enum
from typing import Any, Optional
from uuid import uuid4

from pydantic import BaseModel, Field

from agentmesh.core.agent import Agent, AgentRole
from agentmesh.core.message import Message, MessageType, Thread


class SwarmStrategy(str, Enum):
    """Different ways to coordinate agents."""

    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    DEBATE = "debate"
    HIERARCHICAL = "hierarchical"
    CONSENSUS = "consensus"
    ADAPTIVE = "adaptive"


class SwarmConfig(BaseModel):
    """Configuration for a swarm."""

    name: str = Field(...)
    goal: str = Field(...)
    strategy: SwarmStrategy = Field(SwarmStrategy.ADAPTIVE)
    max_rounds: int = Field(10)
    consensus_threshold: float = Field(0.7)
    timeout_seconds: int = Field(300)
    metadata: dict[str, Any] = Field(default_factory=dict)


class SwarmResult(BaseModel):
    """Result of a swarm execution."""

    success: bool
    output: str
    agent_outputs: dict[str, str] = Field(default_factory=dict)
    rounds: int = 0
    duration_seconds: float = 0.0
    consensus_reached: bool = False
    metadata: dict[str, Any] = Field(default_factory=dict)


class Swarm:
    """A swarm of agents working together."""

    def __init__(self, config: SwarmConfig):
        self.config = config
        self.id = str(uuid4())
        self.agents: dict[str, Agent] = {}
        self.threads: dict[str, Thread] = {}
        self.created_at = datetime.now()
        self._running = False

    def add_agent(self, agent: Agent) -> None:
        self.agents[agent.id] = agent

    def get_agent(self, name: str) -> Optional[Agent]:
        for agent in self.agents.values():
            if agent.name == name:
                return agent
        return None

    async def run(self, task: str, context: Optional[dict[str, Any]] = None) -> SwarmResult:
        """Execute a task with the swarm."""
        start_time = datetime.now()
        self._running = True
        context = context or {}
        context["swarm_goal"] = self.config.goal
        context["task"] = task

        try:
            if self.config.strategy == SwarmStrategy.DEBATE:
                result = await self._run_debate(task, context)
            elif self.config.strategy == SwarmStrategy.PARALLEL:
                result = await self._run_parallel(task, context)
            else:
                result = await self._run_sequential(task, context)

            result.duration_seconds = (datetime.now() - start_time).total_seconds()
            return result
        finally:
            self._running = False

    async def _run_sequential(self, task: str, context: dict) -> SwarmResult:
        outputs = {}
        for agent in self.agents.values():
            msg = Message(sender="orchestrator", recipient=agent.id, type=MessageType.TASK, content=task)
            response = await agent.process(msg, context)
            outputs[agent.name] = response.content

        return SwarmResult(
            success=True,
            output=outputs[list(outputs.keys())[-1]] if outputs else "",
            agent_outputs=outputs,
            rounds=len(self.agents),
        )

    async def _run_parallel(self, task: str, context: dict) -> SwarmResult:
        tasks = []
        for agent in self.agents.values():
            msg = Message(sender="orchestrator", recipient=agent.id, type=MessageType.TASK, content=task)
            tasks.append(agent.process(msg, context))

        responses = await asyncio.gather(*tasks)
        outputs = {r.sender: r.content for r in responses}
        final_output = "\n\n".join([f"## {k}\n{v}" for k, v in outputs.items()])

        return SwarmResult(success=True, output=final_output, agent_outputs=outputs, rounds=1)

    async def _run_debate(self, task: str, context: dict) -> SwarmResult:
        thread = Thread(topic=f"Debate: {task[:50]}")
        outputs = {}

        for agent in self.agents.values():
            msg = Message(sender="orchestrator", recipient=agent.id, type=MessageType.TASK, content=f"State your position on: {task}")
            response = await agent.process(msg, context)
            thread.add_message(response)
            outputs[agent.name] = response.content

        return SwarmResult(success=True, output=self._synthesize(thread), agent_outputs=outputs, rounds=1)

    def _synthesize(self, thread: Thread) -> str:
        all_messages = [m.content for m in thread.messages]
        return "Synthesis:\n\n" + "\n\n".join(all_messages[-3:])

    def status(self) -> dict:
        return {
            "id": self.id,
            "name": self.config.name,
            "agents": len(self.agents),
            "threads": len(self.threads),
            "strategy": self.config.strategy.value,
            "running": self._running,
        }
