"""AgentMesh CLI."""

from __future__ import annotations

import asyncio
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel

from agentmesh import __version__
from agentmesh.core.orchestrator import Orchestrator
from agentmesh.core.swarm import SwarmStrategy
from agentmesh.agents.specialists import (
    CodeReviewAgent, ResearchAgent, PlanningAgent, CreativeAgent, AnalysisAgent
)

app = typer.Typer(name="agentmesh", help="Orchestrate AI agent swarms")
console = Console()


@app.command()
def run(
    task: str = typer.Argument(...),
    agents: str = typer.Option("all", "--agents", "-a"),
    strategy: str = typer.Option("debate", "--strategy", "-s"),
):
    """Execute a task with an agent swarm."""
    console.print(Panel.fit(f"[bold]Task:[/bold] {task}\n[bold]Strategy:[/bold] {strategy}"))

    orchestrator = Orchestrator()
    swarm = orchestrator.create_swarm("cli-swarm", f"Complete: {task}", SwarmStrategy(strategy))

    available = {
        "researcher": ResearchAgent(),
        "planner": PlanningAgent(),
        "creative": CreativeAgent(),
        "analyst": AnalysisAgent(),
        "reviewer": CodeReviewAgent(),
    }

    selected = list(available.values()) if agents == "all" else [available[a.strip()] for a in agents.split(",") if a.strip() in available]

    for agent in selected:
        swarm.add_agent(agent)

    result = asyncio.run(swarm.run(task))

    console.print(f"\n[green]✅ Complete![/green] Rounds: {result.rounds}, Duration: {result.duration_seconds:.2f}s")
    console.print(Panel(result.output, title="Output"))


@app.command()
def demo(topic: str = typer.Argument("AI safety")):
    """Run demo swarm."""
    console.print(Panel.fit(f"[bold]🎭 Demo:[/bold] {topic}"))

    orchestrator = Orchestrator()
    swarm = orchestrator.create_swarm("demo", f"Explore: {topic}", SwarmStrategy.DEBATE)
    swarm.add_agent(ResearchAgent())
    swarm.add_agent(CreativeAgent())
    swarm.add_agent(AnalysisAgent())

    result = asyncio.run(swarm.run(topic))

    for name, output in result.agent_outputs.items():
        console.print(Panel(output, title=f"🤖 {name}"))
    console.print(Panel(result.output, title="📋 Synthesis"))


@app.command()
def agents():
    """List available agents."""
    console.print("Available: researcher, planner, creative, analyst, reviewer, coder, tester, documenter")


@app.command()
def strategies():
    """List strategies."""
    console.print("Available: sequential, parallel, debate, hierarchical, consensus, adaptive")


if __name__ == "__main__":
    app()
