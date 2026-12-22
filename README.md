<div align="center">

# 🐝 AgentMesh

**Orchestrate AI agent swarms that debate, delegate, and deliver**

[![PyPI version](https://badge.fury.io/py/agentmesh.svg)](https://badge.fury.io/py/agentmesh)
[![Tests](https://github.com/Fayaz-Ali56/agentmesh/workflows/Tests/badge.svg)](https://github.com/Fayaz-Ali56/agentmesh/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

[Features](#-features) • [Quickstart](#-quickstart) • [Examples](#-examples) • [Documentation](#-documentation) • [Contributing](#-contributing)

</div>

<img width="900" height="450" alt="demo" src="https://github.com/user-attachments/assets/a60b3831-84af-4d9f-9a1d-ec96fca214cd" />


## 🎯 Why AgentMesh?

Building multi-agent AI systems is **hard**. You need to handle:
- 🔄 Agent communication and message passing
- 🎯 Task decomposition and delegation  
- 🗳️ Consensus building and conflict resolution
- 📊 Result synthesis and quality control
- ⚡ Parallel execution and error handling

**AgentMesh handles all of this in 5 lines of code.**

```python
from agentmesh import Swarm, SwarmConfig, SwarmStrategy
from agentmesh.agents.specialists import ResearchAgent, PlanningAgent

swarm = Swarm(SwarmConfig(name="my-swarm", goal="Build a feature", strategy=SwarmStrategy.DEBATE))
swarm.add_agent(ResearchAgent())
swarm.add_agent(PlanningAgent())
result = await swarm.run("Design a real-time collaboration system")
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🧠 **6 Coordination Strategies** | Sequential, Parallel, Debate, Hierarchical, Consensus, Adaptive |
| 🤖 **8 Pre-built Agents** | Researcher, Planner, Creative, Analyst, Reviewer, Coder, Tester, Documenter |
| 🔌 **Multi-LLM Support** | OpenAI, Anthropic, Ollama (local models) |
| 🌐 **Web Dashboard** | Real-time FastAPI dashboard with WebSocket updates |
| 🔗 **MCP Integration** | Connect to Claude Desktop, Cursor, Windsurf |
| 🛠️ **Tool System** | Extensible tool registry for function calling |
| 🎨 **Beautiful CLI** | Rich terminal interface with progress tracking |
| 📦 **Type Safe** | Full Pydantic models with type hints |
| 🧪 **Well Tested** | Comprehensive test suite |
| 🚀 **Production Ready** | Async/await, error handling, timeouts |

---

## 🚀 Quickstart

### Installation

```bash
pip install agentmesh

# With all features
pip install agentmesh[all]

# With web dashboard
pip install agentmesh[web]
```

### 30-Second Example

```bash
# Run the demo
agentmesh demo "Should startups use microservices or monoliths?"
```

```python
import asyncio
from agentmesh import Swarm, SwarmConfig, SwarmStrategy
from agentmesh.agents.specialists import ResearchAgent, CreativeAgent, AnalysisAgent

async def main():
    # Create a debate swarm
    swarm = Swarm(SwarmConfig(
        name="innovation-debate",
        goal="Find the best solution",
        strategy=SwarmStrategy.DEBATE,
        max_rounds=3,
    ))

    # Add diverse perspectives
    swarm.add_agent(ResearchAgent("researcher"))
    swarm.add_agent(CreativeAgent("visionary"))
    swarm.add_agent(AnalysisAgent("pragmatist"))

    # Let them debate
    result = await swarm.run("How can we reduce urban traffic by 50%?")

    print(result.output)

asyncio.run(main())
```

**Output:**
```
🎭 DEBATE RESULTS
════════════════════════════════════════════════════════════

🤖 RESEARCHER:
Studies show congestion pricing reduced traffic 30% in London...

🤖 VISIONARY:
What if we reimagined cities around walking and micro-mobility...

🤖 PRAGMATIST:
Immediate wins: optimize traffic light timing, remote work incentives...

📋 SYNTHESIS:
Combine congestion pricing (proven) with remote work policies 
(immediate) and long-term urban redesign (visionary)...

⏱️ Duration: 4.23s | 🔄 Rounds: 2
```

---

## 📚 Examples

### Code Review Swarm

```python
from agentmesh.agents.specialists import CodeReviewAgent, AnalysisAgent

swarm = Swarm(SwarmConfig(
    name="code-review",
    goal="Thorough code review",
    strategy=SwarmStrategy.PARALLEL,
))

swarm.add_agent(CodeReviewAgent("security-reviewer"))
swarm.add_agent(AnalysisAgent("quality-analyst"))

result = await swarm.run(f"Review this code:\n\n{code}")
```

### Custom Agent

```python
from agentmesh import Agent, AgentConfig, AgentRole

class DataScienceAgent(Agent):
    def __init__(self):
        super().__init__(AgentConfig(
            name="data-scientist",
            role=AgentRole.SPECIALIST,
            description="ML and data analysis expert",
        ))

    async def process(self, message, context):
        # Your custom logic here
        analysis = analyze_data(message.content)
        return await self.send(analysis, recipient=message.sender)

swarm.add_agent(DataScienceAgent())
```

### Web Dashboard

```bash
# Start the dashboard
agentmesh dashboard

# Open http://localhost:8080
```

---

## 🧠 Coordination Strategies

| Strategy | Best For | How It Works |
|----------|----------|--------------|
| **Sequential** | Pipelines | One agent after another |
| **Parallel** | Independent tasks | All agents simultaneously |
| **Debate** | Complex decisions | Structured argumentation |
| **Hierarchical** | Large projects | Manager delegates to workers |
| **Consensus** | Critical choices | Vote until agreement |
| **Adaptive** | Unknown problems | Dynamic strategy selection |

---

## 🔌 LLM Providers

```python
from agentmesh.llm import OpenAIClient, AnthropicClient, OllamaClient

# OpenAI
client = OpenAIClient(model="gpt-4", api_key="sk-...")

# Anthropic
client = AnthropicClient(model="claude-3-sonnet-20240229")

# Local models (free, private)
client = OllamaClient(model="llama3")
```

---

## 🛠️ CLI Reference

```bash
# Run a task with agents
agentmesh run "Design a database schema" --agents researcher,planner --strategy debate

# Interactive demo
agentmesh demo "AI safety in autonomous vehicles"

# Start web dashboard
agentmesh dashboard

# List available agents
agentmesh agents

# List strategies
agentmesh strategies

# Initialize a project
agentmesh init --name my-project --goal "Build something amazing"
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│           Orchestrator                  │
│  (Manages multiple swarms, routes tasks)│
└─────────────────┬───────────────────────┘
                  │
    ┌─────────────┼─────────────┐
    ▼             ▼             ▼
┌────────┐   ┌────────┐   ┌────────┐
│ Swarm 1│   │ Swarm 2│   │ Swarm 3│
│(Debate)│   │(Parallel)│  │(Consensus)│
└───┬────┘   └───┬────┘   └───┬────┘
    │            │            │
    ▼            ▼            ▼
┌─────────────────────────────────────┐
│         Agent Pool                  │
│  🔍 Researcher  🎨 Creative        │
│  📋 Planner     🔍 Analyst         │
│  🔒 Reviewer    ⚙️  Executor       │
│  💻 Coder       🧪 Tester          │
│  📝 Documenter                     │
└─────────────────────────────────────┘
```

---

## 📖 Documentation

- [Getting Started](docs/getting-started.md)
- [Core Concepts](docs/concepts.md)
- [Building Custom Agents](docs/custom-agents.md)
- [Strategies Deep Dive](docs/strategies.md)
- [API Reference](docs/api.md)
- [Web Dashboard](docs/web-dashboard.md)
- [MCP Integration](docs/mcp-integration.md)

---

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md).

```bash
# Setup dev environment
git clone https://github.com/Fayaz-Ali56/agentmesh.git
cd agentmesh
pip install -e ".[dev]"

# Run tests
pytest

# Lint
ruff check src/
```

---

## 📜 License

MIT License - see [LICENSE](LICENSE)

---

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=Fayaz-Ali56/agentmesh&type=Date)](https://star-history.com/#Fayaz-Ali56/agentmesh&Date)

---

<div align="center">

**Built with ❤️ by the AgentMesh community**

[⭐ Star us on GitHub](https://github.com/Fayaz-Ali56/agentmesh) • [🐛 Report Bug](https://github.com/Fayaz-Ali56/agentmesh/issues) • [💡 Request Feature](https://github.com/Fayaz-Ali56/agentmesh/issues)

</div>
