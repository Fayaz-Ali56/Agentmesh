"""Web UI server."""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from agentmesh.core.orchestrator import Orchestrator


class WebUIServer:
    def __init__(self, orchestrator: Orchestrator, port: int = 8080):
        self.orchestrator = orchestrator
        self.port = port
        self.app = FastAPI(title="AgentMesh")

        @self.app.get("/", response_class=HTMLResponse)
        async def home():
            return "<h1>🐝 AgentMesh Dashboard</h1><p>Real-time swarm monitoring</p>"

        @self.app.get("/api/stats")
        async def stats():
            return self.orchestrator.get_stats()

    def run(self):
        import uvicorn
        uvicorn.run(self.app, host="0.0.0.0", port=self.port)
