"""
AgentMesh: Orchestrate AI agent swarms that debate, delegate, and deliver.
"""

__version__ = "1.0.0"
__author__ = "Fayaz Ali"

from agentmesh.core.swarm import Swarm
from agentmesh.core.agent import Agent, AgentRole
from agentmesh.core.message import Message, MessageType
from agentmesh.core.orchestrator import Orchestrator

__all__ = [
    "Swarm",
    "Agent",
    "AgentRole",
    "Message",
    "MessageType",
    "Orchestrator",
    "__version__",
]
