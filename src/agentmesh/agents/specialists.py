"""Specialized agent implementations for common tasks."""

from __future__ import annotations

from typing import Any

from agentmesh.core.agent import AgentConfig, AgentRole, FunctionAgent
from agentmesh.core.message import Message


class CodeReviewAgent(FunctionAgent):
    """Agent specialized in code review."""

    def __init__(self, name: str = "code-reviewer"):
        config = AgentConfig(
            name=name,
            role=AgentRole.REVIEWER,
            description="Reviews code for quality, security, and best practices",
        )
        super().__init__(config, self._review)

    def _review(self, message: Message, context: dict[str, Any]) -> str:
        code = message.content
        issues = []

        if "eval(" in code:
            issues.append("⚠️ Security: Avoid using eval()")
        if "except:" in code:
            issues.append("⚠️ Error Handling: Bare except clause")
        if "print(" in code:
            issues.append("ℹ️ Style: Consider using logging instead of print")

        return "Code Review:\n" + "\n".join(issues) if issues else "✅ Code looks good!"


class ResearchAgent(FunctionAgent):
    """Agent specialized in research."""

    def __init__(self, name: str = "researcher"):
        config = AgentConfig(
            name=name,
            role=AgentRole.RESEARCHER,
            description="Researches topics and gathers information",
        )
        super().__init__(config, self._research)

    def _research(self, message: Message, context: dict[str, Any]) -> str:
        return f"Research on: {message.content[:100]}...\n\nKey findings and analysis."


class PlanningAgent(FunctionAgent):
    """Agent specialized in planning."""

    def __init__(self, name: str = "planner"):
        config = AgentConfig(
            name=name,
            role=AgentRole.PLANNER,
            description="Breaks down tasks into actionable steps",
        )
        super().__init__(config, self._plan)

    def _plan(self, message: Message, context: dict[str, Any]) -> str:
        return f"Plan for: {message.content[:100]}...\n\nPhase 1: Foundation\nPhase 2: Development\nPhase 3: Launch"


class CreativeAgent(FunctionAgent):
    """Agent specialized in creative tasks."""

    def __init__(self, name: str = "creative"):
        config = AgentConfig(
            name=name,
            role=AgentRole.SPECIALIST,
            description="Generates creative solutions",
        )
        super().__init__(config, self._create)

    def _create(self, message: Message, context: dict[str, Any]) -> str:
        return f"Creative approaches for: {message.content[:100]}...\n\n1. Inversion\n2. Combination\n3. Constraint removal"


class AnalysisAgent(FunctionAgent):
    """Agent specialized in analysis."""

    def __init__(self, name: str = "analyst"):
        config = AgentConfig(
            name=name,
            role=AgentRole.CRITIC,
            description="Analyzes and critiques proposals",
        )
        super().__init__(config, self._analyze)

    def _analyze(self, message: Message, context: dict[str, Any]) -> str:
        return f"Analysis of: {message.content[:100]}...\n\nStrengths and weaknesses identified."


class CodingAgent(FunctionAgent):
    """Agent specialized in writing code."""

    def __init__(self, name: str = "coder"):
        config = AgentConfig(
            name=name,
            role=AgentRole.EXECUTOR,
            description="Writes clean, efficient code",
        )
        super().__init__(config, self._code)

    def _code(self, message: Message, context: dict[str, Any]) -> str:
        return f"Code for: {message.content[:100]}...\n\n```python\n# Implementation\n```"


class TestingAgent(FunctionAgent):
    """Agent specialized in writing tests."""

    def __init__(self, name: str = "tester"):
        config = AgentConfig(
            name=name,
            role=AgentRole.REVIEWER,
            description="Writes comprehensive tests",
        )
        super().__init__(config, self._test)

    def _test(self, message: Message, context: dict[str, Any]) -> str:
        return f"Tests for: {message.content[:100]}...\n\n```python\n# Test suite\n```"


class DocumentationAgent(FunctionAgent):
    """Agent specialized in documentation."""

    def __init__(self, name: str = "documenter"):
        config = AgentConfig(
            name=name,
            role=AgentRole.SPECIALIST,
            description="Writes clear documentation",
        )
        super().__init__(config, self._document)

    def _document(self, message: Message, context: dict[str, Any]) -> str:
        return f"Documentation for: {message.content[:100]}...\n\n## Overview\n## Quick Start\n## API Reference"
