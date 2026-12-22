# Getting Started with AgentMesh

## Installation

```bash
pip install agentmesh
```

## Your First Swarm

```python
import asyncio
from agentmesh import Swarm, SwarmConfig, SwarmStrategy
from agentmesh.agents.specialists import ResearchAgent, PlanningAgent

async def main():
    swarm = Swarm(SwarmConfig(name="my-first-swarm", goal="Research and plan", strategy=SwarmStrategy.SEQUENTIAL))
    swarm.add_agent(ResearchAgent())
    swarm.add_agent(PlanningAgent())
    result = await swarm.run("Research best practices")
    print(result.output)

asyncio.run(main())
```
