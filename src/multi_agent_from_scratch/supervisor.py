from __future__ import annotations

from sophons.agents.agent import Agent
from sophons.integrations.models.deepseek import DeepSeekModel
from sophons.tools import AgentTool

from .agents import math_agent, research_agent, writer_agent
from .config import settings


def build_supervisor() -> Agent:
    specialists = [
        AgentTool(
            name="research",
            description="Searches the web for current, accurate information on any topic.",
            agent=research_agent(),
        ),
        AgentTool(
            name="math",
            description="Solves calculations, equations, and numerical problems step by step.",
            agent=math_agent(),
        ),
        AgentTool(
            name="writer",
            description="Takes facts or results and writes a clear, well-structured answer.",
            agent=writer_agent(),
        ),
    ]

    return Agent(
        model=DeepSeekModel(model="deepseek-reasoner", api_key=settings.deepseek_api_key, thinking=True),
        tools=specialists,
        system_prompt=(
            "You are a supervisor coordinating a team of specialists. "
            "You have access to a research specialist, a math specialist, and a writing specialist. "
            "Use them in whatever order and combination the task requires. "
            "Combine their outputs into a single, complete answer."
        ),
    )
