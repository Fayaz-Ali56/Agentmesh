# Building Custom Agents

```python
from agentmesh import Agent, AgentConfig, AgentRole

class MyAgent(Agent):
    def __init__(self):
        super().__init__(AgentConfig(name="my-agent", role=AgentRole.SPECIALIST))

    async def process(self, message, context):
        return await self.send("Processed!", recipient=message.sender)
```
