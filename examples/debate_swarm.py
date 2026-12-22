"""Debate swarm example."""

import asyncio
from agentmesh import Swarm, SwarmConfig, SwarmStrategy
from agentmesh.agents.specialists import ResearchAgent, CreativeAgent, AnalysisAgent

async def main():
    swarm = Swarm(SwarmConfig(name="debate", goal="Find best solution", strategy=SwarmStrategy.DEBATE))
    swarm.add_agent(ResearchAgent())
    swarm.add_agent(CreativeAgent())
    swarm.add_agent(AnalysisAgent())

    result = await swarm.run("How to reduce urban traffic?")
    print(result.output)

asyncio.run(main())
