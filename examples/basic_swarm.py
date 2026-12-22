"""Basic AgentMesh example."""

import asyncio
from agentmesh import Swarm, SwarmConfig, SwarmStrategy
from agentmesh.agents.specialists import ResearchAgent, PlanningAgent

async def main():
    swarm = Swarm(SwarmConfig(name="basic", goal="Research and plan", strategy=SwarmStrategy.SEQUENTIAL))
    swarm.add_agent(ResearchAgent())
    swarm.add_agent(PlanningAgent())

    result = await swarm.run("Research best practices for real-time collaboration")
    print(result.output)

asyncio.run(main())
