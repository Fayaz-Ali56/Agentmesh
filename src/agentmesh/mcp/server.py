"""MCP Server for AgentMesh."""

from agentmesh.core.orchestrator import Orchestrator


class AgentMeshMCPServer:
    def __init__(self, orchestrator: Orchestrator):
        self.orchestrator = orchestrator

    def get_tools(self):
        return [
            {"name": "create_swarm", "description": "Create a new swarm"},
            {"name": "run_task", "description": "Execute a task"},
            {"name": "get_stats", "description": "Get statistics"},
        ]
