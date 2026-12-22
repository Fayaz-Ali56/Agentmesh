"""Basic tests."""

from agentmesh.core.message import Message, MessageType
from agentmesh.core.agent import AgentConfig, AgentRole
from agentmesh.core.swarm import Swarm, SwarmConfig


def test_message():
    msg = Message(sender="a1", type=MessageType.TASK, content="Test")
    assert msg.sender == "a1"


def test_swarm():
    config = SwarmConfig(name="test", goal="Test")
    swarm = Swarm(config)
    assert swarm.config.name == "test"
