from __future__ import annotations

from sophons.agents.agent import Agent
from sophons.integrations.models.deepseek import DeepSeekModel
from sophons.integrations.tools import tavily_web_search

from .config import settings


def research_agent() -> Agent:
    return Agent(
        model=DeepSeekModel(model="deepseek-reasoner", api_key=settings.deepseek_api_key, thinking=True),
        tools=[tavily_web_search(api_key=settings.tavily_api_key)],
        system_prompt=(
            "You are a research specialist. Use web search to find current, accurate information. "
            "Ground every claim in what you retrieve. Be specific: names, dates, numbers."
        ),
    )


def math_agent() -> Agent:
    return Agent(
        model=DeepSeekModel(model="deepseek-chat", api_key=settings.deepseek_api_key),
        system_prompt=(
            "You are a math specialist. Solve calculations step by step. "
            "Show your working clearly. Use plain text only — no LaTeX, no special symbols."
        ),
    )


def writer_agent() -> Agent:
    return Agent(
        model=DeepSeekModel(model="deepseek-chat", api_key=settings.deepseek_api_key),
        system_prompt=(
            "You are a writing specialist. Take information provided to you and turn it into "
            "a clear, well-structured answer. Be concise. Do not search for new information — "
            "work only with what you are given."
        ),
    )
