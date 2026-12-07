# File: registry.py
# Brief: Agent Registry: translate an agent's name into the agent
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

from ptcg.agents import Agent
from ptcg.agents.random_agent import random_agent

AGENTS: dict[str, Agent] = {
    "random": random_agent,
}


def get_agent(name: str) -> Agent:
    """Return the agent registered under `name`."""
    if name not in AGENTS:
        raise ValueError(f"Unknown agent {name!r}. Known agents: {', '.join(AGENTS)}")

    return AGENTS[name]
