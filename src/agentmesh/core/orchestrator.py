"""High-level orchestrator for managing multiple swarms."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional
from uuid import uuid4

from pydantic import BaseModel, Field

from agentmesh.core.swarm import Swarm, SwarmConfig, SwarmResult, SwarmStrategy
from agentmesh.core.agent import Agent, AgentConfig, AgentRole


class OrchestratorConfig(BaseModel):
    """Configuration for the orchestrator."""

    name: str = Field("agentmesh-orchestrator")
    max_concurrent_swarms: int = Field(5)
    default_strategy: SwarmStrategy = Field(SwarmStrategy.ADAPTIVE)
    metadata: dict[str, Any] = Field(default_factory=dict)


class Orchestrator:
    """Manages multiple swarms and routes tasks."""

    def __init__(self, config: Optional[OrchestratorConfig] = None):
        self.config = config or OrchestratorConfig()
        self.id = str(uuid4())
        self.swarms: dict[str, Swarm] = {}
        self.agent_pool: dict[str, Agent] = {}
        self.history: list[dict[str, Any]] = []
        self.created_at = datetime.now()

    def create_swarm(self, name: str, goal: str, strategy: Optional[SwarmStrategy] = None, **kwargs) -> Swarm:
        config = SwarmConfig(name=name, goal=goal, strategy=strategy or self.config.default_strategy, **kwargs)
        swarm = Swarm(config)
        self.swarms[swarm.id] = swarm
        return swarm

    def create_agent(self, name: str, role: AgentRole, description: str = "", **kwargs) -> AgentConfig:
        return AgentConfig(name=name, role=role, description=description, **kwargs)

    async def execute(self, task: str, swarm_id: Optional[str] = None, context: Optional[dict[str, Any]] = None) -> SwarmResult:
        if swarm_id and swarm_id in self.swarms:
            swarm = self.swarms[swarm_id]
        elif self.swarms:
            swarm = list(self.swarms.values())[-1]
        else:
            swarm = self.create_swarm(name="default", goal="Complete the given task")

        result = await swarm.run(task, context)

        self.history.append({
            "timestamp": datetime.now().isoformat(),
            "task": task,
            "swarm_id": swarm.id,
            "success": result.success,
            "duration": result.duration_seconds,
        })

        return result

    def get_stats(self) -> dict[str, Any]:
        total_tasks = len(self.history)
        successful = sum(1 for h in self.history if h["success"])

        return {
            "id": self.id,
            "swarms": len(self.swarms),
            "agent_pool": len(self.agent_pool),
            "total_tasks": total_tasks,
            "successful_tasks": successful,
            "success_rate": successful / total_tasks if total_tasks > 0 else 0,
            "created_at": self.created_at.isoformat(),
        }

    def list_swarms(self) -> list[dict[str, Any]]:
        return [swarm.status() for swarm in self.swarms.values()]
